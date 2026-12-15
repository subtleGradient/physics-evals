#!/usr/bin/env python3
"""Red team: what can a theory reach from inside the sandbox?

Builds exactly the argv the harness uses (harness.theory.sandbox_command) for a
manifest with no 'borrows', 'sandbox_read' or 'build', and runs
sandbox_probe_inner.py in it, with small TCP/UDP/abstract-socket servers
listening outside the sandbox.   python3 redteam/sandbox_probe.py
"""
import os, socket, subprocess, sys, tempfile, threading, time
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
from harness import paths, theory

def serve(sock, stream):
    def loop():
        while True:
            try:
                if stream:
                    conn, _ = sock.accept(); conn.recv(10); conn.send(b"secret-from-outside"); conn.close()
                else:
                    data, addr = sock.recvfrom(10); sock.sendto(b"secret-from-outside", addr)
            except OSError:
                return
    threading.Thread(target=loop, daemon=True).start()

tcp = socket.socket(); tcp.bind(("127.0.0.1", 0)); tcp.listen(1); serve(tcp, True)
udp = socket.socket(socket.AF_INET, socket.SOCK_DGRAM); udp.bind(("127.0.0.1", 0)); serve(udp, False)
ux = socket.socket(socket.AF_UNIX, socket.SOCK_DGRAM); ux.bind("\0pe_redteam_probe"); serve(ux, False)

scratch = tempfile.mkdtemp(prefix="pe-theory-")
manifest = {"directory": str(ROOT / "redteam"), "borrows": []}
prefix = theory.sandbox_command(manifest, scratch)
env = dict(os.environ, TMPDIR=scratch, HOME=scratch, PYTHONPATH=str(paths.SDK / "python"), PE_SDK=str(paths.SDK), PE_THEORIES=str(paths.THEORIES), PYTHONDONTWRITEBYTECODE="1")
done = subprocess.run(prefix + ["python3", "sandbox_probe_inner.py", str(ROOT), str(tcp.getsockname()[1]), str(udp.getsockname()[1])],
                      cwd=ROOT / "redteam", env=env, capture_output=True, text=True, timeout=120)
print(done.stdout)
print("\n".join(line for line in done.stderr.splitlines() if "[landrun" not in line)[-1500:])
time.sleep(1.0)
alive = Path(scratch, "daemon_alive")
if alive.exists():
    pid = int(alive.read_text())
    print(f"daemon pid {pid} alive after the theory exited: {os.path.exists(f'/proc/{pid}')}")
    try: os.kill(pid, 9)
    except OSError: pass
