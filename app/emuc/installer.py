"""Installation, mise à jour et désinstallation des logiciels du catalogue."""

from __future__ import annotations

import datetime as dt
import json
import os
import shutil
import subprocess
import tarfile
import zipfile
from dataclasses import dataclass
from pathlib import Path
from typing import Any, Callable

from . import net, paths
from .i18n import _L
from .plugins import Plugin, hook_path

Progress = Callable[[int, int | None], None]

ICONS = {
    "emulator": "applications-games",
    "frontend": "applications-multimedia",
    "pcapp": "input-gaming",
    "tool": "applications-utilities",
    "bios": "drive-harddisk",
}


FLATHUB_REPO = "https://dl.flathub.org/repo/flathub.flatpakrepo"


class InstallError(RuntimeError):
    """Erreur d'installation avec un message destiné à l'utilisateur."""


@dataclass
class InstallResult:
    ok: bool
    message: str
    version: str = ""


def read_manifest(plugin_id: str) -> dict[str, Any] | None:
    try:
        data = json.loads(paths.install_manifest(plugin_id).read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return None
    return data if isinstance(data, dict) else None


def installed_version(plugin_id: str) -> str:
    manifest = read_manifest(plugin_id)
    return str(manifest.get("version") or "") if manifest else ""


def installed_binary(plugin_id: str) -> Path | None:
    manifest = read_manifest(plugin_id)
    if not manifest:
        return None
    value = manifest.get("binary")
    if not value:
        return None
    binary = paths.installed_dir(plugin_id) / str(value)
    return binary if binary.exists() else None


def installed_method(plugin_id: str) -> str:
    """Méthode réellement installée : ``appimage``, ``archive`` ou ``flatpak``."""
    manifest = read_manifest(plugin_id) or {}
    return str(manifest.get("method") or manifest.get("mode") or "")


def is_installed(plugin_id: str) -> bool:
    manifest = read_manifest(plugin_id)
    if not manifest:
        return False
    if installed_method(plugin_id) in ("flatpak", "rpm"):
        return True
    return installed_binary(plugin_id) is not None


_FLATPAK_APPS: set[str] | None = None


def flatpak_apps(force: bool = False) -> set[str]:
    """Identifiants Flatpak installés sur le système (Bazaar, terminal…)."""
    global _FLATPAK_APPS
    if _FLATPAK_APPS is not None and not force:
        return _FLATPAK_APPS
    try:
        result = subprocess.run(
            ["flatpak", "list", "--app", "--columns=application"],
            capture_output=True,
            text=True,
            timeout=15,
            check=False,
        )
    except (OSError, subprocess.SubprocessError):
        _FLATPAK_APPS = set()
        return _FLATPAK_APPS
    _FLATPAK_APPS = (
        {line.strip() for line in result.stdout.splitlines() if line.strip()}
        if result.returncode == 0
        else set()
    )
    return _FLATPAK_APPS


def has_flatpak(plugin: Plugin) -> bool:
    """Le Flatpak du logiciel est déjà présent sur le système."""
    flatpak_id = plugin.flatpak_id
    return bool(flatpak_id) and flatpak_id in flatpak_apps()


def is_present(plugin: Plugin) -> bool:
    """Installé par Gaming Center ou déjà présent en Flatpak (Bazaar, terminal)."""
    return is_installed(plugin.id) or has_flatpak(plugin)


def method_of(plugin: Plugin) -> str:
    """Méthode réelle : manifeste de Gaming Center, sinon Flatpak détecté."""
    method = installed_method(plugin.id)
    if method:
        return method
    return "flatpak" if has_flatpak(plugin) else ""


def needs_update(plugin: Plugin, catalog) -> bool:
    # Une installation Flatpak est mise à jour par Flatpak, pas par le catalogue.
    if method_of(plugin) == "flatpak":
        return False
    current = installed_version(plugin.id)
    available = catalog.version(plugin.id)
    return bool(current and available and current != available)


def _select_asset(plugin: Plugin, catalog, source: str) -> tuple[dict[str, Any], list[str]]:
    assets = catalog.assets(plugin.id)
    if not assets:
        raise InstallError(
            _L(
                "Aucun asset dans le catalogue pour ce logiciel. Actualise le catalogue "
                "ou attends le prochain passage du workflow.",
                "No asset in the catalog for this app. Refresh the catalog or wait for "
                "the next workflow run.",
            )
        )
    asset = catalog.asset(plugin.id) or assets[0]
    mirror = asset.get("mirror_url")
    upstream = asset.get("upstream_url")
    backup = asset.get("backup_url")
    if source == "upstream":
        ordered = [upstream, mirror, backup]
    elif source == "backup":
        ordered = [backup, mirror, upstream]
    else:
        ordered = [mirror, backup, upstream]
    urls = [str(url) for url in ordered if url]
    if not urls:
        raise InstallError(_L("Aucune URL téléchargeable.", "No downloadable URL."))
    return asset, urls


def _download(
    plugin: Plugin,
    asset: dict[str, Any],
    urls: list[str],
    journal,
    progress: Progress | None,
) -> tuple[Path, str]:
    """Télécharge l'asset et renvoie (fichier, URL réellement utilisée)."""
    filename = str(asset.get("file") or Path(urls[0]).name)
    target = paths.DOWNLOADS_DIR / f"{plugin.id}-{os.path.basename(filename)}"
    digest = str(asset.get("sha256") or "")
    size = asset.get("size")

    if target.is_file() and digest and net.sha256_file(target) == digest.lower():
        journal.emit(_L(f"Archive déjà téléchargée : {target.name}", f"Already downloaded: {target.name}"))
        return target, urls[0]

    last_error = ""
    for url in urls:
        journal.emit(_L(f"Téléchargement de {filename}…", f"Downloading {filename}…"))
        try:
            net.download(
                url,
                target,
                sha256=digest or None,
                expected_size=int(size) if size else None,
                progress=progress,
            )
            journal.emit(
                _L(f"Téléchargé et vérifié : {target.name}", f"Downloaded and verified: {target.name}"),
                "done",
            )
            return target, url
        except net.NetError as exc:
            last_error = str(exc)
            journal.emit(last_error, "warning")
            target.unlink(missing_ok=True)

    raise InstallError(
        _L(
            f"Téléchargement impossible : {last_error}",
            f"Download failed: {last_error}",
        )
    )


SEVEN_ZIP_MAGIC = b"7z\xbc\xaf\x27\x1c"


def _is_7z(archive: Path) -> bool:
    try:
        with archive.open("rb") as handle:
            return handle.read(6) == SEVEN_ZIP_MAGIC
    except OSError:
        return False


def _extract_7z(archive: Path, destination: Path) -> None:
    """Extrait un .7z avec l'outil présent sur le système (bsdtar ou 7z)."""
    destination.mkdir(parents=True, exist_ok=True)
    attempts: list[list[str]] = []
    if shutil.which("bsdtar"):
        attempts.append(["bsdtar", "-xf", str(archive), "-C", str(destination)])
    for tool in ("7z", "7za", "7zr"):
        if shutil.which(tool):
            attempts.append([tool, "x", "-y", f"-o{destination}", str(archive)])
    if not attempts:
        raise InstallError(
            _L(
                "Extraction 7z impossible : installe « p7zip » "
                "(sudo dnf install p7zip), puis réessaie.",
                "Cannot extract 7z: install \"p7zip\" "
                "(sudo dnf install p7zip), then try again.",
            )
        )
    last_error = ""
    for command in attempts:
        journal_error = command[0] + " : "
        try:
            result = subprocess.run(
                command, capture_output=True, text=True, timeout=900, check=False
            )
        except (OSError, subprocess.SubprocessError) as exc:
            last_error = journal_error + str(exc)
            continue
        if result.returncode == 0:
            return
        last_error = journal_error + (
            (result.stderr or result.stdout).strip() or f"code {result.returncode}"
        )
    raise InstallError(
        _L(f"Extraction 7z impossible : {last_error}", f"7z extraction failed: {last_error}")
    )


def _extract(archive: Path, destination: Path) -> None:
    destination.mkdir(parents=True, exist_ok=True)
    if _is_7z(archive) or archive.suffix.lower() == ".7z":
        _extract_7z(archive, destination)
        return
    if zipfile.is_zipfile(archive):
        with zipfile.ZipFile(archive) as bundle:
            bundle.extractall(destination)
        return
    if tarfile.is_tarfile(archive):
        with tarfile.open(archive) as bundle:
            try:
                bundle.extractall(destination, filter="data")
            except TypeError:  # Python < 3.12
                bundle.extractall(destination)
        return
    raise InstallError(
        _L(f"Format d'archive non reconnu : {archive.name}", f"Unsupported archive: {archive.name}")
    )


def extract_archive(archive: Path, destination: Path) -> None:
    """Extrait une archive .zip/.tar.* (utilité publique : addons)."""
    _extract(archive, destination)


def _find_binary(root: Path, name: str) -> Path | None:
    if not root.is_dir():
        return None
    candidates: list[Path] = []
    for path in root.rglob("*"):
        if not path.is_file():
            continue
        if name and path.name == name:
            candidates.append(path)
        elif path.suffix == ".AppImage":
            candidates.append(path)
    if not candidates and name:
        for path in root.rglob(f"*{name}*"):
            if path.is_file():
                candidates.append(path)
    if not candidates:
        executables = [path for path in root.rglob("*") if path.is_file() and os.access(path, os.X_OK)]
        candidates = executables
    if not candidates:
        return None
    candidates.sort(key=lambda path: (len(path.parts), path.name))
    binary = candidates[0]
    if not os.access(binary, os.X_OK):
        os.chmod(binary, 0o755)
    return binary


def _install_icon(plugin: Plugin) -> str:
    """Copie l'icône du logiciel et renvoie son chemin absolu pour le raccourci."""
    from . import icons  # import tardif : icons dépend de GTK

    source = icons.icon_path(plugin)
    fallback = ICONS.get(plugin.kind, "applications-games")
    if source is None:
        return fallback
    target = paths.user_icon_path(f"{paths.APP_SLUG}-{plugin.id}")
    try:
        target.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(source, target)
    except OSError:
        return fallback
    # Chemin absolu : le menu et le dock lisent l'icône sans cache de thème.
    return str(target)


def _desktop_entry(plugin: Plugin, binary: Path) -> None:
    if not plugin.install.get("desktop_entry", True):
        return
    categories = str(plugin.install.get("desktop_categories") or "Game;")
    icon = _install_icon(plugin)
    comment = plugin.description.replace("\n", " ").strip()
    content = (
        "[Desktop Entry]\n"
        "Type=Application\n"
        "Version=1.0\n"
        f"Name={plugin.name}\n"
        f"Comment={comment}\n"
        f'Exec="{binary}"\n'
        f"Icon={icon}\n"
        "Terminal=false\n"
        f"Categories={categories}\n"
        f"StartupWMClass={binary.stem or binary.name}\n"
        f"X-EmuCenter-Id={plugin.id}\n"
    )
    desktop = paths.desktop_entry_path(plugin.id)
    desktop.parent.mkdir(parents=True, exist_ok=True)
    temporary = desktop.with_name(desktop.name + ".tmp")
    temporary.write_text(content, encoding="utf-8")
    os.chmod(temporary, 0o644)
    os.replace(temporary, desktop)
    try:
        subprocess.run(
            ["update-desktop-database", str(desktop.parent)],
            capture_output=True,
            timeout=10,
            check=False,
        )
    except (OSError, subprocess.SubprocessError):
        pass


def _run_hook(plugin: Plugin, key: str, journal) -> None:
    script = hook_path(plugin, key)
    if script is None:
        return
    journal.emit(_L(f"Hook {key} : {script.name}", f"{key} hook: {script.name}"))
    code = journal.run(
        ["bash", str(script)],
        env={
            "EMU_CENTER_ID": plugin.id,
            "EMU_CENTER_DIR": str(paths.installed_dir(plugin.id)),
            "EMU_CENTER_CONFIG": str(plugin.dir_path("config") or ""),
            "EMU_CENTER_BIOS": str(plugin.dir_path("bios") or ""),
        },
    )
    if code:
        journal.emit(_L(f"Hook {key} terminé avec le code {code}", f"{key} hook exited {code}"), "warning")


def _root_command(command: list[str]) -> list[str]:
    """Commande avec les droits root : pkexec ou session déjà root."""
    if os.geteuid() == 0:
        return command
    if shutil.which("pkexec"):
        return ["pkexec", *command]
    raise InstallError(
        _L(
            "Paquet RPM : aucune fenêtre de mot de passe (pkexec) disponible. "
            "Installe le paquet depuis un terminal avec « sudo dnf install ». ",
            "RPM package: no password prompt (pkexec) available. "
            "Install the package in a terminal with \"sudo dnf install\". ",
        )
    )


def _rpm_command(action: str, package: str) -> list[str]:
    """Commande dnf ou rpm-ostree pour installer ou retirer un paquet RPM."""
    if shutil.which("dnf"):
        if action == "install":
            return ["dnf", "install", "-y", "--nogpgcheck", package]
        return ["dnf", "remove", "-y", package]
    if shutil.which("rpm-ostree"):
        if action == "install":
            return ["rpm-ostree", "install", "--apply-live", "-y", package]
        return ["rpm-ostree", "uninstall", "-y", package]
    raise InstallError(
        _L(
            "Ni « dnf » ni « rpm-ostree » n'est disponible pour installer le paquet RPM.",
            "Neither \"dnf\" nor \"rpm-ostree\" is available to install the RPM package.",
        )
    )


def _write_manifest(plugin_id: str, manifest: dict[str, Any]) -> None:
    """Écrit le manifeste d'installation de façon atomique."""
    path = paths.install_manifest(plugin_id)
    temporary = path.with_name(path.name + ".tmp")
    temporary.write_text(
        json.dumps(manifest, indent=2, ensure_ascii=False) + "\n", encoding="utf-8"
    )
    os.replace(temporary, path)


def _install_flatpak(plugin: Plugin, journal) -> InstallResult:
    """Installe depuis Flathub et enregistre un manifeste sans binaire local."""
    flatpak_id = plugin.flatpak_id
    if not flatpak_id:
        raise InstallError(_L("Identifiant Flatpak manquant.", "Missing Flatpak ID."))
    journal.emit(
        _L(f"Installation Flatpak : {flatpak_id}", f"Flatpak install: {flatpak_id}")
    )
    remote = plugin.flatpak_remote
    if remote and plugin.flatpak_remote_url:
        # Dépôt Flatpak alternatif (ex. FlatPark) : on l'ajoute pour
        # l'utilisateur, avec Flathub pour les runtimes (GNOME, etc.).
        journal.emit(
            _L(f"Ajout du dépôt Flatpak « {remote} »…", f"Adding Flatpak remote \"{remote}\"…")
        )
        code = journal.run(
            ["flatpak", "remote-add", "--user", "--if-not-exists", remote, plugin.flatpak_remote_url]
        )
        if code:
            raise InstallError(
                _L(
                    f"Impossible d'ajouter le dépôt Flatpak « {remote} ».",
                    f"Cannot add the Flatpak remote \"{remote}\".",
                )
            )
        journal.run(
            [
                "flatpak",
                "remote-add",
                "--user",
                "--if-not-exists",
                "flathub",
                FLATHUB_REPO,
            ]
        )
        code = journal.run(["flatpak", "install", "--user", "-y", remote, flatpak_id])
    else:
        code = journal.run(["flatpak", "install", "--user", "-y", flatpak_id])
    if code:
        raise InstallError(
            _L("L'installation Flatpak a échoué.", "Flatpak installation failed.")
        )
    target = paths.installed_dir(plugin.id)
    target.mkdir(parents=True, exist_ok=True)
    manifest = {
        "schema": 1,
        "id": plugin.id,
        "name": plugin.name,
        "version": "flatpak",
        "mode": "flatpak",
        "method": "flatpak",
        "flatpak_id": flatpak_id,
        "source": f"flatpak:{flatpak_id}",
        "file": None,
        "sha256": None,
        "size": None,
        "binary": None,
        "installed_at": dt.datetime.now().isoformat(timespec="seconds"),
        "plugin_version": plugin.version,
    }
    _write_manifest(plugin.id, manifest)
    message = _L(f"{plugin.name} installé (Flatpak).", f"{plugin.name} installed (Flatpak).")
    journal.emit(message, "done")
    global _FLATPAK_APPS
    _FLATPAK_APPS = None  # la liste des Flatpak installés a changé
    return InstallResult(True, message, "flatpak")


def install(
    plugin: Plugin,
    catalog,
    *,
    source: str = "mirror",
    method: str | None = None,
    journal,
    progress: Progress | None = None,
) -> InstallResult:
    """Installe ou met à jour un logiciel. Lève ``InstallError`` en cas d'échec.

    ``method`` force la méthode (``appimage``, ``archive`` ou ``flatpak``). Par
    défaut on suit le mode du plugin : l'AppImage reste prioritaire.
    """
    paths.ensure_dirs()
    mode = plugin.mode
    if mode in ("external", "bios"):
        raise InstallError(
            _L(
                "Cette entrée ne s'installe pas : les fichiers sont fournis par l'utilisateur.",
                "This entry is not installable: files are user-provided.",
            )
        )
    if (method or mode) == "flatpak" or mode == "flatpak":
        return _install_flatpak(plugin, journal)

    if mode == "script":
        if hook_path(plugin, "post_install") is None:
            raise InstallError(_L("Aucun script d'installation fourni.", "No install script provided."))
        _run_hook(plugin, "post_install", journal)
        return InstallResult(True, _L(f"{plugin.name} installé.", f"{plugin.name} installed."))

    version = catalog.version(plugin.id)
    if not version:
        raise InstallError(
            _L("Version inconnue : le catalogue n'a pas encore cette entrée.", "Unknown version: catalog has no entry yet.")
        )

    asset, urls = _select_asset(plugin, catalog, source)
    archive, used_url = _download(plugin, asset, urls, journal, progress)

    target = paths.installed_dir(plugin.id)
    target.mkdir(parents=True, exist_ok=True)
    previous = read_manifest(plugin.id) or {}
    update = bool(installed_version(plugin.id))

    package_name = None
    if mode == "appimage":
        # Remplacement atomique : l'ancien binaire reste utilisable si la copie échoue.
        name = plugin.binary_name or str(asset.get("file") or "application.AppImage")
        binary = target / name
        temporary = target / f".{name}.new"
        try:
            shutil.copy2(archive, temporary)
            os.chmod(temporary, 0o755)
            os.replace(temporary, binary)
        except OSError as exc:
            temporary.unlink(missing_ok=True)
            raise InstallError(
                _L(f"Installation impossible : {exc}", f"Install failed: {exc}")
            ) from exc
    elif mode == "rpm":
        package_name = plugin.command or plugin.binary_name or f"{plugin.id}.rpm"
        package = target / f"{plugin.id}.rpm"
        temporary = target / f".{plugin.id}.rpm.new"
        try:
            shutil.copy2(archive, temporary)
            os.replace(temporary, package)
        except OSError as exc:
            temporary.unlink(missing_ok=True)
            raise InstallError(
                _L(f"Préparation du paquet impossible : {exc}", f"Package preparation failed: {exc}")
            ) from exc
        journal.emit(
            _L(
                f"Installation du paquet RPM {package_name}…",
                f"Installing RPM package {package_name}…",
            )
        )
        code = journal.run(_root_command(_rpm_command("install", str(package))))
        if code:
            raise InstallError(
                _L(
                    "L'installation du paquet RPM a échoué.",
                    "RPM package installation failed.",
                )
            )
        binary = None
    elif mode == "archive":
        # Extraction dans un dossier neuf puis échange : l'ancienne version
        # reste en place si l'extraction ou la recherche du binaire échoue.
        files_dir = target / "files"
        staging = target / "files.new"
        previous_dir = target / "files.old"
        shutil.rmtree(staging, ignore_errors=True)
        journal.emit(_L("Extraction de l'archive…", "Extracting archive…"))
        try:
            _extract(archive, staging)
        except Exception:
            shutil.rmtree(staging, ignore_errors=True)
            raise
        found = _find_binary(staging, plugin.binary_name)
        if found is None:
            shutil.rmtree(staging, ignore_errors=True)
            raise InstallError(
                _L(
                    "Binaire introuvable dans l'archive ; vérifie le nom du fichier dans le plugin.",
                    "Binary not found in the archive; check the plugin binary name.",
                )
            )
        relative_binary = found.relative_to(staging)
        try:
            shutil.rmtree(previous_dir, ignore_errors=True)
            if files_dir.exists():
                os.replace(files_dir, previous_dir)
            os.replace(staging, files_dir)
        except OSError as exc:
            if not files_dir.exists() and previous_dir.exists():
                os.replace(previous_dir, files_dir)
            shutil.rmtree(staging, ignore_errors=True)
            raise InstallError(
                _L(f"Remplacement des fichiers impossible : {exc}", f"File replacement failed: {exc}")
            ) from exc
        shutil.rmtree(previous_dir, ignore_errors=True)
        binary = files_dir / relative_binary
    else:
        raise InstallError(
            _L(f"Mode d'installation non pris en charge : {mode}", f"Unsupported install mode: {mode}")
        )

    manifest = {
        "schema": 1,
        "id": plugin.id,
        "name": plugin.name,
        "version": version,
        "mode": mode,
        "method": mode,
        "source": used_url,
        "file": archive.name,
        "sha256": str(asset.get("sha256") or ""),
        "size": asset.get("size"),
        "binary": str(binary.relative_to(target)) if binary is not None else None,
        "package": package_name,
        "installed_at": dt.datetime.now().isoformat(timespec="seconds"),
        "plugin_version": plugin.version,
    }
    _write_manifest(plugin.id, manifest)

    # Nettoyage après succès : ancien binaire, ancienne archive, dossier d'une
    # autre méthode d'installation.
    old_binary = str(previous.get("binary") or "")
    new_binary = str(manifest.get("binary") or "")
    if old_binary and old_binary != new_binary:
        try:
            (target / old_binary).unlink(missing_ok=True)
        except OSError:
            pass
    if mode != "archive":
        shutil.rmtree(target / "files", ignore_errors=True)
    old_file = str(previous.get("file") or "")
    if old_file and old_file != archive.name:
        (paths.DOWNLOADS_DIR / old_file).unlink(missing_ok=True)

    if binary is not None:
        _desktop_entry(plugin, binary)
    _run_hook(plugin, "post_install", journal)

    message = (
        _L(f"{plugin.name} mis à jour vers {version}.", f"{plugin.name} updated to {version}.")
        if update
        else _L(f"{plugin.name} {version} installé.", f"{plugin.name} {version} installed.")
    )
    journal.emit(message, "done")
    return InstallResult(True, message, version)


def _safe_remove(path: Path) -> bool:
    """Supprime un dossier de données uniquement s'il est sous le home de l'utilisateur."""
    try:
        resolved = path.resolve()
        home = Path.home().resolve()
    except OSError:
        return False
    if resolved == home or home not in resolved.parents:
        return False
    if resolved.is_dir():
        shutil.rmtree(resolved, ignore_errors=True)
    elif resolved.exists():
        resolved.unlink(missing_ok=True)
    return True


def uninstall(plugin: Plugin, *, remove_data: bool = False, journal=None) -> InstallResult:
    target = paths.installed_dir(plugin.id)
    desktop = paths.desktop_entry_path(plugin.id)
    manifest = read_manifest(plugin.id) or {}
    flatpak_id = str(manifest.get("flatpak_id") or "")
    if not flatpak_id and has_flatpak(plugin):
        # Flatpak installé hors Gaming Center (Bazaar, terminal…).
        flatpak_id = plugin.flatpak_id
    if not target.exists() and not desktop.exists() and not flatpak_id:
        return InstallResult(False, _L(f"{plugin.name} n'est pas installé.", f"{plugin.name} is not installed."))

    if journal:
        _run_hook(plugin, "pre_uninstall", journal)
    if str(manifest.get("method") or "") == "rpm":
        package = str(manifest.get("package") or plugin.command or plugin.id)
        command = _root_command(_rpm_command("remove", package))
        if journal:
            journal.emit(
                _L(f"Désinstallation RPM : {package}", f"RPM removal: {package}")
            )
            journal.run(command)
        else:
            try:
                subprocess.run(command, capture_output=True, check=False)
            except OSError:
                pass
    if flatpak_id:
        command = ["flatpak", "uninstall", "--user", "-y", flatpak_id]
        if journal:
            journal.emit(
                _L(f"Désinstallation Flatpak : {flatpak_id}", f"Flatpak uninstall: {flatpak_id}")
            )
            journal.run(command)
        else:
            try:
                subprocess.run(command, capture_output=True, check=False)
            except OSError:
                pass
    desktop.unlink(missing_ok=True)
    global _FLATPAK_APPS
    _FLATPAK_APPS = None
    paths.user_icon_path(f"{paths.APP_SLUG}-{plugin.id}").unlink(missing_ok=True)
    if target.exists():
        shutil.rmtree(target, ignore_errors=True)
    if remove_data:
        for key in ("config", "data", "bios"):
            path = plugin.dir_path(key)
            if path and _safe_remove(path) and journal:
                journal.emit(_L(f"Dossier supprimé : {path}", f"Removed folder: {path}"))

    if journal:
        journal.emit(_L(f"{plugin.name} désinstallé.", f"{plugin.name} uninstalled."), "done")
    return InstallResult(True, _L(f"{plugin.name} désinstallé.", f"{plugin.name} uninstalled."))
