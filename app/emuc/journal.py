"""Journal d'exécution : lignes horodatées, fichier quotidien, abonnés UI."""

from __future__ import annotations

import datetime as dt
import os
import subprocess
import threading
from pathlib import Path
from typing import Callable, Sequence

from . import paths

Listener = Callable[[str], None]


class Journal:
    """Collecte les messages d'une tâche et les diffuse à l'interface."""

    def __init__(self) -> None:
        self._lines: list[str] = []
        self._listeners: list[Listener] = []
        self._lock = threading.Lock()

    def subscribe(self, listener: Listener) -> None:
        with self._lock:
            self._listeners.append(listener)

    def unsubscribe(self, listener: Listener) -> None:
        with self._lock:
            if listener in self._listeners:
                self._listeners.remove(listener)

    def emit(self, text: str, level: str = "info") -> None:
        stamp = dt.datetime.now().strftime("%H:%M:%S")
        prefix = {"error": "✗ ", "warning": "⚠ ", "done": "✓ "}.get(level, "")
        line = f"[{stamp}] {prefix}{text}"
        with self._lock:
            self._lines.append(line)
            listeners = list(self._listeners)
        self._append_file(line)
        for listener in listeners:
            try:
                listener(line)
            except Exception:  # noqa: BLE001 - un abonné cassé ne doit rien bloquer
                pass

    def lines(self) -> list[str]:
        with self._lock:
            return list(self._lines)

    def clear(self) -> None:
        with self._lock:
            self._lines.clear()

    @staticmethod
    def _append_file(line: str) -> None:
        try:
            paths.LOG_DIR.mkdir(parents=True, exist_ok=True)
            name = dt.date.today().isoformat() + ".log"
            with (paths.LOG_DIR / name).open("a", encoding="utf-8") as handle:
                handle.write(line + "\n")
        except OSError:
            pass

    def run(
        self,
        command: Sequence[str],
        cwd: Path | None = None,
        env: dict[str, str] | None = None,
    ) -> int:
        """Exécute une commande et diffuse sa sortie ligne par ligne."""
        self.emit("$ " + " ".join(str(part) for part in command))
        child_env = os.environ.copy()
        child_env.update({"PYTHONUNBUFFERED": "1", "LC_ALL": "C.UTF-8"})
        if env:
            child_env.update(env)
        try:
            process = subprocess.Popen(
                [str(part) for part in command],
                cwd=str(cwd) if cwd else None,
                env=child_env,
                stdout=subprocess.PIPE,
                stderr=subprocess.STDOUT,
                text=True,
                bufsize=1,
            )
        except FileNotFoundError:
            self.emit(f"Commande introuvable : {command[0]}", "error")
            return 127
        except OSError as exc:
            self.emit(str(exc), "error")
            return 126
        assert process.stdout is not None
        for line in process.stdout:
            self.emit(line.rstrip("\n"))
        code = process.wait()
        if code:
            self.emit(f"Code de sortie : {code}", "error")
        return code
