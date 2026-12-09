#!/usr/bin/env bash
# Installation d'Gaming Center (Fedora, GTK4 / Libadwaita).
# Usage : ./install.sh [--source DIR] [--uninstall]
set -euo pipefail

SRC="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
SOURCE="$SRC"
PREFIX="/opt/emu-center"
BIN="/usr/local/bin/emu-center"
DESKTOP="/usr/share/applications/emu-center.desktop"
ICON="/usr/share/pixmaps/emu-center.png"
ICON_ROOT="/usr/share/icons/hicolor"
MODE="install"

usage() {
    cat <<'EOF'
Usage : install.sh [options]

  --source DIR   dossier de l'application à installer (défaut : ce dossier)
  --uninstall    supprime Gaming Center du système
  -h, --help     affiche cette aide
EOF
}

while [ $# -gt 0 ]; do
    case "$1" in
        --source)
            SOURCE="$(cd "$2" && pwd)"
            shift 2
            ;;
        --uninstall)
            MODE="uninstall"
            shift
            ;;
        -h|--help)
            usage
            exit 0
            ;;
        *)
            echo "Option inconnue : $1" >&2
            usage >&2
            exit 2
            ;;
    esac
done

if [ "$(id -u)" -ne 0 ]; then
    exec pkexec bash "$0" "$@"
fi

if [ "$MODE" = "uninstall" ]; then
    rm -rf "$PREFIX"
    rm -f "$BIN" "$DESKTOP" "$ICON"
    for size in 48 64 128 256 512; do
        rm -f "$ICON_ROOT/${size}x${size}/apps/emu-center.png"
    done
    gtk-update-icon-cache -f -t "$ICON_ROOT" >/dev/null 2>&1 || true
    update-desktop-database /usr/share/applications >/dev/null 2>&1 || true
    echo "Gaming Center désinstallé."
    exit 0
fi

if ! python3 -c "import gi" >/dev/null 2>&1; then
    if command -v dnf >/dev/null 2>&1; then
        echo "Installation des dépendances GTK4 / Libadwaita…"
        dnf install -y python3-gobject gtk4 libadwaita desktop-file-utils
    else
        echo "PyGObject manquant : installe python3-gobject, gtk4 et libadwaita." >&2
        exit 1
    fi
fi

# RetroArch est publié en .7z : il faut un outil pour l'extraire.
if ! command -v bsdtar >/dev/null 2>&1 \
   && ! command -v 7z >/dev/null 2>&1 \
   && ! command -v 7za >/dev/null 2>&1 \
   && ! command -v 7zr >/dev/null 2>&1; then
    if command -v dnf >/dev/null 2>&1; then
        echo "Installation de p7zip (archives .7z)…"
        dnf install -y p7zip >/dev/null 2>&1 || true
    fi
fi

if [ ! -f "$SOURCE/emu-center" ]; then
    echo "Source invalide : $SOURCE" >&2
    exit 1
fi

install -d -m 0755 "$PREFIX"
rm -rf "$PREFIX/app" "$PREFIX/bundled"
cp -a "$SOURCE" "$PREFIX/app"

REPO_ROOT="$(cd "$SOURCE/.." && pwd)"
install -d -m 0755 "$PREFIX/app/bundled"
if [ -d "$REPO_ROOT/plugins" ]; then
    cp -a "$REPO_ROOT/plugins" "$PREFIX/app/bundled/plugins"
fi
if [ -d "$REPO_ROOT/catalog" ]; then
    cp -a "$REPO_ROOT/catalog" "$PREFIX/app/bundled/catalog"
fi
for name in CHANGELOG.md CHANGELOG.en.md; do
    if [ -f "$REPO_ROOT/$name" ]; then
        cp -a "$REPO_ROOT/$name" "$PREFIX/app/$name"
    fi
done

# Un dossier source réextrait peut garder d'anciens plugins (entrée déplacée
# de dossier dans sources.yml). On ne garde que ceux de plugins/index.json.
if [ -f "$PREFIX/app/bundled/plugins/index.json" ]; then
    python3 - "$PREFIX/app/bundled/plugins" <<'PY' || true
import json, sys
from pathlib import Path

base = Path(sys.argv[1])
try:
    index = json.loads((base / "index.json").read_text(encoding="utf-8"))
except (OSError, ValueError):
    raise SystemExit(0)

wanted = set()
for item in index.get("plugins") or []:
    path = str(item.get("path") or "")
    if path.startswith("plugins/"):
        path = path[len("plugins/"):]
    if path:
        wanted.add(path)

for path in base.glob("*/*.json"):
    if f"{path.parent.name}/{path.name}" not in wanted:
        path.unlink()
        print(f"Plugin obsolète supprimé : {path.parent.name}/{path.name}")
PY
fi

# Lien symbolique, pas une copie : le lanceur résout son chemin réel et
# retrouve ainsi le paquet emuc installé dans $PREFIX/app.
ln -sfn "$PREFIX/app/emu-center" "$BIN"
install -m 0644 "$PREFIX/app/emu-center.desktop" "$DESKTOP"
chmod 0755 "$PREFIX/app/emu-center"

for size in 48 64 128 256 512; do
    if [ -f "$PREFIX/app/icons/$size/emu-center.png" ]; then
        install -Dm0644 "$PREFIX/app/icons/$size/emu-center.png" \
            "$ICON_ROOT/${size}x${size}/apps/emu-center.png"
    fi
done
if [ -f "$PREFIX/app/icons/512/emu-center.png" ]; then
    install -Dm0644 "$PREFIX/app/icons/512/emu-center.png" "$ICON"
fi
gtk-update-icon-cache -f -t "$ICON_ROOT" >/dev/null 2>&1 || true
update-desktop-database /usr/share/applications >/dev/null 2>&1 || true

VERSION="$(cat "$PREFIX/app/version.txt" 2>/dev/null || echo "0.0.0")"
echo "Gaming Center $VERSION installé dans $PREFIX."
# Vérification rapide : le lanceur doit trouver le paquet emuc.
if "$BIN" --version >/dev/null 2>&1; then
    echo "Lanceur vérifié : emu-center $VERSION"
else
    echo "Attention : le lanceur n'a pas répondu correctement." >&2
    echo "Diagnostic : python3 -c 'import gi' && $BIN --version" >&2
fi
echo "Lance-le depuis le menu des applications ou avec : emu-center"
