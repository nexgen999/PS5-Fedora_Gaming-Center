"""Plugins Steam : Millennium, Decky Loader et LuaTools (état, installation, entretien)."""

from __future__ import annotations

import os
import shutil
import subprocess
from pathlib import Path

from . import net
from .i18n import _L

MILLENNIUM_INSTALL_URL = "https://steambrew.app/install.sh"
# Installateurs officiels de Decky (dépôt SteamDeckHomebrew/decky-installer).
DECKY_INSTALLER_URL = (
    "https://github.com/SteamDeckHomebrew/decky-installer/releases/latest/download/"
    "decky_installer.desktop"
)
DECKY_SCRIPT_URL = (
    "https://github.com/SteamDeckHomebrew/decky-installer/releases/latest/download/"
    "install_release.sh"
)
# LuaTools (luatools-moon) : miroir GitLab, car git.salamithecat.com est
# protégé par Cloudflare (curl reçoit une page « Just a moment… »).
LUATOOLS_GITLAB_URL = "https://gitlab.com/rafiekun-lab/luatools-moon"
LUATOOLS_FORGEJO_URL = "https://git.salamithecat.com/luatools-linux/luatools-linux"
LUATOOLS_SITE_URL = "https://lua.tools"
LUATOOLS_INSTALL_URL = f"{LUATOOLS_GITLAB_URL}/-/raw/main/install.sh"
LUATOOLS_UNINSTALL_URL = f"{LUATOOLS_GITLAB_URL}/-/raw/main/uninstall.sh"
# Désinstalleurs officiels (Millennium garde thèmes et réglages ; Decky garde
# sa configuration, le stack LuaTools retire ce qu'il a installé).
MILLENNIUM_UNINSTALL_URL = "https://steambrew.app/uninstall.sh"
DECKY_UNINSTALL_URL = (
    "https://github.com/SteamDeckHomebrew/decky-installer/releases/latest/download/"
    "uninstall.sh"
)
# Wrapper SLSsteam : c'est lui qui injecte SLSsteam, Lumen et Decky dans Steam.
STEAM_WRAPPER = "$HOME/.local/share/SLSsteam/path/steam"
# Le terminal reste ouvert à la fin pour lire le résultat.
KEEP_OPEN = '; echo; read -r -p "Press Enter to close…" _'
MILLENNIUM_INSTALL = f'curl -fsSL "{MILLENNIUM_INSTALL_URL}" | bash{KEEP_OPEN}'
DECKY_INSTALL = f'curl -L "{DECKY_SCRIPT_URL}" | sh{KEEP_OPEN}'
MILLENNIUM_UNINSTALL = f'curl -fsSL "{MILLENNIUM_UNINSTALL_URL}" | bash{KEEP_OPEN}'
DECKY_UNINSTALL = f'curl -L "{DECKY_UNINSTALL_URL}" | sh{KEEP_OPEN}'
LUATOOLS_INSTALL = f'curl -fsSL "{LUATOOLS_INSTALL_URL}" | bash{KEEP_OPEN}'
LUATOOLS_DECKY_INSTALL = (
    f'curl -fsSL "{LUATOOLS_INSTALL_URL}" | bash -s -- --decky{KEEP_OPEN}'
)
LUATOOLS_UNINSTALL = f'curl -fsSL "{LUATOOLS_UNINSTALL_URL}" | bash{KEEP_OPEN}'
LUATOOLS_DECKY_UNINSTALL = (
    f'curl -fsSL "{LUATOOLS_UNINSTALL_URL}" | bash; '
    f'curl -L "{DECKY_UNINSTALL_URL}" | sh{KEEP_OPEN}'
)
# Installation complète : Steam natif RPM s'il manque, puis slsteam-moon,
# Lumen, le plugin LuaTools et Decky Loader (option --decky).
# Millennium est volontairement exclu : il bloque le port CEF 8080 dont Decky
# et Lumen ont besoin.
STACK_INSTALL_COMMAND = (
    "if command -v steam >/dev/null 2>&1; then "
    "echo 'Steam natif déjà installé.'; "
    "else echo 'Steam natif absent : installation du paquet RPM…'; "
    "sudo dnf install -y steam || exit 1; fi; "
    f'curl -fsSL "{LUATOOLS_INSTALL_URL}" | bash -s -- --decky'
)
STACK_INSTALL = f"{STACK_INSTALL_COMMAND}{KEEP_OPEN}"
# Relance des services : retire l'ancien fichier de port Lumen (resté d'une
# session précédente), relance Lumen puis Decky (plugin_loader.service).
RESTART_SERVICES_COMMAND = (
    'rm -f "$HOME/.local/share/Lumen/cef_port"; '
    "systemctl --user restart lumen.service 2>/dev/null || "
    "echo 'lumen.service absent (LuaTools non installé).'; "
    "if systemctl cat plugin_loader.service >/dev/null 2>&1; then "
    "sudo systemctl restart plugin_loader.service; "
    "else echo 'plugin_loader.service absent (Decky Loader non installé).'; fi"
)
RESTART_SERVICES = f"{RESTART_SERVICES_COMMAND}{KEEP_OPEN}"
# Redémarre Steam par le wrapper SLSsteam : fermeture propre, attente, puis
# relance par le wrapper (injection SLSsteam + Lumen + Decky).
RESTART_STEAM_COMMAND = (
    "unset LD_LIBRARY_PATH LD_PRELOAD LD_AUDIT STEAM_RUNTIME_LIBRARY_PATH STEAM_ZENITY; "
    f'wrapper="{STEAM_WRAPPER}"; '
    'if [ ! -x "$wrapper" ]; then '
    "echo 'Wrapper SLSsteam introuvable. Installe LuaTools avant.'; exit 1; fi; "
    'rm -f "$HOME/.local/share/Lumen/cef_port"; '
    "if pgrep -x steam >/dev/null 2>&1 || pgrep -x steamwebhelper >/dev/null 2>&1; then "
    "echo 'Fermeture de Steam…'; "
    "if command -v steam >/dev/null 2>&1; then steam -shutdown >/dev/null 2>&1 || true; fi; "
    "i=0; while [ $i -lt 120 ] && "
    "(pgrep -x steam >/dev/null 2>&1 || pgrep -x steamwebhelper >/dev/null 2>&1); "
    "do sleep 0.1; i=$((i + 1)); done; "
    "if pgrep -x steam >/dev/null 2>&1 || pgrep -x steamwebhelper >/dev/null 2>&1; then "
    "pkill -TERM -x steam 2>/dev/null || true; "
    "pkill -TERM -x steamwebhelper 2>/dev/null || true; sleep 3; fi; "
    "if pgrep -x steam >/dev/null 2>&1 || pgrep -x steamwebhelper >/dev/null 2>&1; then "
    "pkill -KILL -x steam 2>/dev/null || true; "
    "pkill -KILL -x steamwebhelper 2>/dev/null || true; sleep 1; fi; fi; "
    "sleep 0.5; echo 'Lancement de Steam par le wrapper SLSsteam…'; "
    '(setsid nohup "$wrapper" >/dev/null 2>&1 </dev/null &)'
)
RESTART_STEAM = f"{RESTART_STEAM_COMMAND}{KEEP_OPEN}"

# Terminaux connus : préfixe qui lance « bash -c <script> » dans une fenêtre.
TERMINALS = (
    ("ptyxis", ["ptyxis", "--"]),
    ("kgx", ["kgx", "--"]),
    ("gnome-terminal", ["gnome-terminal", "--"]),
    ("konsole", ["konsole", "-e"]),
    ("xfce4-terminal", ["xfce4-terminal", "-x"]),
    ("xterm", ["xterm", "-e"]),
)

# Dossiers Steam où poser .cef-enable-remote-debugging (RPM et Flatpak), wiki.
STEAM_FOLDERS = (
    ".steam/steam",
    ".local/share/Steam",
    ".var/app/com.valvesoftware.Steam/.steam/steam",
    ".var/app/com.valvesoftware.Steam/.local/share/Steam",
)
CEF_MARKER = ".cef-enable-remote-debugging"
PLUGIN_LOADER_UNIT = "plugin_loader.service"
# Commande du wiki, utilisée en secours quand pkexec n'est pas disponible.
DECKY_FIX_COMMAND = (
    "mkdir -p ~/.steam/steam ~/.local/share/Steam "
    "~/.var/app/com.valvesoftware.Steam/.steam/steam "
    "~/.var/app/com.valvesoftware.Steam/.local/share/Steam && "
    "touch ~/.steam/steam/.cef-enable-remote-debugging "
    "~/.local/share/Steam/.cef-enable-remote-debugging "
    "~/.var/app/com.valvesoftware.Steam/.steam/steam/.cef-enable-remote-debugging "
    "~/.var/app/com.valvesoftware.Steam/.local/share/Steam/.cef-enable-remote-debugging && "
    "sudo systemctl restart plugin_loader.service"
)


def millennium_installed() -> bool:
    """Millennium est installé (emplacement système ou utilisateur)."""
    return Path("/usr/lib/millennium").is_dir() or (
        Path.home() / ".local/share/millennium"
    ).is_dir()


def decky_installed() -> bool:
    """Decky Loader est installé : l'installateur crée ~/homebrew."""
    return (Path.home() / "homebrew").is_dir()


def luatools_installed() -> bool:
    """LuaTools/luatools-moon est installé : Lumen ou le wrapper SLSsteam."""
    home = Path.home()
    return (home / ".local/share/Lumen/lumen").is_file() or (
        home / ".local/share/SLSsteam/path/steam"
    ).exists()


def steam_native_installed() -> bool:
    """Steam natif (paquet RPM) est présent : commande steam ou /usr/bin/steam."""
    return shutil.which("steam") is not None or Path("/usr/bin/steam").exists()


def downloads_dir() -> Path:
    """Dossier Téléchargements de l'utilisateur (xdg-user-dir si présent)."""
    tool = shutil.which("xdg-user-dir")
    if tool:
        try:
            result = subprocess.run(
                [tool, "DOWNLOAD"], capture_output=True, text=True, timeout=5, check=False
            )
            value = result.stdout.strip()
            if result.returncode == 0 and value and value != str(Path.home()):
                return Path(value)
        except (OSError, subprocess.SubprocessError):
            pass
    return Path.home() / "Downloads"


def decky_installer_path() -> Path:
    return downloads_dir() / "decky_installer.desktop"


def terminal_command(script: str) -> list[str] | None:
    """Commande qui ouvre un terminal et y lance le script, sinon None."""
    for name, prefix in TERMINALS:
        if shutil.which(name):
            return [*prefix, "bash", "-c", script]
    return None


def run_in_terminal(script: str) -> tuple[bool, str]:
    """Ouvre un terminal et y lance le script. (False, commande) sans terminal."""
    command = terminal_command(script)
    if command is None:
        return False, script
    try:
        subprocess.Popen(
            command,
            start_new_session=True,
            stdout=subprocess.DEVNULL,
            stderr=subprocess.DEVNULL,
        )
    except OSError:
        return False, script
    return True, ""


def download_decky_installer(journal) -> Path:
    """Télécharge decky_installer.desktop dans le dossier Téléchargements."""
    target = decky_installer_path()
    target.parent.mkdir(parents=True, exist_ok=True)
    journal.emit(
        _L("Téléchargement de decky_installer.desktop…", "Downloading decky_installer.desktop…")
    )
    net.download(DECKY_INSTALLER_URL, target)
    target.chmod(0o755)
    journal.emit(
        _L(f"Installateur enregistré : {target}", f"Installer saved: {target}"), "done"
    )
    return target


def launch_decky_installer() -> tuple[bool, str]:
    """Lance le .desktop avec « gio launch » : la commande adaptée du wiki."""
    target = decky_installer_path()
    if not target.is_file():
        return False, _L(
            "Télécharge d'abord l'installateur Decky.", "Download the Decky installer first."
        )
    tool = shutil.which("gio")
    command = [tool, "launch", str(target)] if tool else ["xdg-open", str(target)]
    try:
        subprocess.Popen(
            command,
            start_new_session=True,
            stdout=subprocess.DEVNULL,
            stderr=subprocess.DEVNULL,
        )
    except OSError as exc:
        return False, str(exc)
    return True, ""


def _root_command(command: list[str]) -> list[str] | None:
    """Commande avec les droits root : pkexec ou session déjà root."""
    if os.geteuid() == 0:
        return command
    if shutil.which("pkexec"):
        return ["pkexec", *command]
    return None


def add_fix_files() -> list[Path]:
    """Crée .cef-enable-remote-debugging dans chaque dossier Steam du wiki."""
    created: list[Path] = []
    home = Path.home()
    for relative in STEAM_FOLDERS:
        try:
            folder = home / relative
            folder.mkdir(parents=True, exist_ok=True)
            marker = folder / CEF_MARKER
            marker.touch()
            created.append(marker)
        except OSError:
            continue
    return created


def add_decky_fix(journal) -> tuple[bool, str]:
    """Fix du wiki si Decky n'apparaît pas : fichiers partout + service relancé."""
    created = add_fix_files()
    for marker in created:
        journal.emit(f"{CEF_MARKER} : {marker}")
    if not created:
        return False, _L(
            "Impossible de créer le fichier du fix Decky.",
            "Cannot create the Decky fix file.",
        )
    command = _root_command(["systemctl", "restart", PLUGIN_LOADER_UNIT])
    if command is None:
        # Sans pkexec : la commande exacte du wiki dans un terminal (sudo).
        started, _script = run_in_terminal(DECKY_FIX_COMMAND + KEEP_OPEN)
        if started:
            journal.emit(DECKY_FIX_COMMAND)
            return True, _L(
                "Fix Decky lancé dans un terminal (mot de passe demandé).",
                "Decky fix started in a terminal (asks for your password).",
            )
        journal.emit(DECKY_FIX_COMMAND, "warning")
        return False, _L(
            "Fichiers créés. Redémarre le service avec : sudo systemctl restart plugin_loader.service",
            "Files created. Restart the service with: sudo systemctl restart plugin_loader.service",
        )
    code = journal.run(command)
    if code:
        return False, _L(
            "Fichiers créés, mais le redémarrage de plugin_loader.service a échoué.",
            "Files created, but restarting plugin_loader.service failed.",
        )
    return True, _L("Fix Decky ajouté. Redémarre Steam.", "Decky fix added. Restart Steam.")
