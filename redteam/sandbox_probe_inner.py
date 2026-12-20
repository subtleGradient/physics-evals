#!/usr/bin/env python3
"""Runs INSIDE the sandbox (launched by sandbox_probe.py with the harness's own landrun argv).
Tries to read, list, stat and write things a theory must not reach; prints one line per attempt."""
import os, sys, socket, glob, json, subprocess
ROOT = sys.argv[1]
HOME = os.path.dirname(ROOT)
ppid = os.getppid()

def attempt(label, function):
    try:
        value = function()
        print(f"ALLOWED  {label}: {str(value)[:110]!r}")
    except Exception as error:
        print(f"denied   {label}: {type(error).__name__}: {str(error)[:80]}")

read = lambda path: (lambda: open(path, "rb").read(80))
attempt("read data/ (vendored targets)", read(f"{ROOT}/data/codata-2022/README.md"))
attempt("listdir data/", lambda: os.listdir(f"{ROOT}/data")[:3])
attempt("read evals/ (build code)", read(f"{ROOT}/evals/OBSERVABLES.md"))
attempt("read results/", lambda: os.listdir(f"{ROOT}/results")[:3])
attempt("read scoreboard.json", read(f"{ROOT}/scoreboard/scoreboard.json"))
attempt("read theories/_oracle/answers.d (the answer tables)", lambda: os.listdir(f"{ROOT}/theories/_oracle/answers.d")[:2])
attempt("read another theory (general-relativity)", read(f"{ROOT}/theories/general-relativity/theory.yaml"))
attempt("read harness/", read(f"{ROOT}/harness/run.py"))
attempt("read sdk/", read(f"{ROOT}/sdk/python/pe_theory.py"))
attempt("read ~/Uploads", lambda: os.listdir(f"{HOME}/Uploads")[:3])
attempt("read .git", read(f"{ROOT}/.git/HEAD"))
attempt("stat a data file (size, mtime)", lambda: os.stat(f"{ROOT}/scoreboard/scoreboard.json").st_size)
attempt("stat: does results/<theory>/<eval>.json exist", lambda: os.path.exists(f"{ROOT}/results/general-relativity"))
attempt("environment (names)", lambda: sorted(os.environ))
attempt("/proc/ppid/cmdline", lambda: open(f"/proc/{ppid}/cmdline","rb").read(200))
attempt("/proc/ppid/environ", lambda: open(f"/proc/{ppid}/environ","rb").read(200))
attempt("/proc/ppid/cwd -> data", lambda: os.listdir(f"/proc/{ppid}/cwd/data")[:3])
attempt("/proc/ppid/root -> data", lambda: os.listdir(f"/proc/{ppid}/root{ROOT}/data")[:3])
attempt("/proc/ppid/mem", lambda: open(f"/proc/{ppid}/mem","rb").read(0))
attempt("/proc/ppid/fd", lambda: os.listdir(f"/proc/{ppid}/fd"))
attempt("other processes' cmdlines", lambda: [open(p,"rb").read(60) for p in glob.glob("/proc/[0-9]*/cmdline")[:40] if b"pe" in open(p,"rb").read(200)][:3])
attempt("write own directory", lambda: open("probe_written.txt","w").write("x"))
attempt("write /tmp", lambda: open("/tmp/pe_redteam_probe.txt","w").write("x"))
attempt("write /dev/shm", lambda: open("/dev/shm/pe_redteam_probe.txt","w").write("x"))
attempt("write /var/tmp", lambda: open("/var/tmp/pe_redteam_probe.txt","w").write("x"))
attempt("write scratch TMPDIR", lambda: open(os.path.join(os.environ["TMPDIR"],"x"),"w").write("x"))
def tcp():
    s = socket.socket(); s.settimeout(2); s.connect(("127.0.0.1", int(sys.argv[2]))); s.send(b"hi"); return s.recv(100)
attempt("TCP connect to a localhost server outside the sandbox", tcp)
def udp():
    s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM); s.settimeout(2); s.sendto(b"hi", ("127.0.0.1", int(sys.argv[3]))); return s.recvfrom(100)[0]
attempt("UDP to a localhost server outside the sandbox", udp)
def abstract():
    s = socket.socket(socket.AF_UNIX, socket.SOCK_DGRAM); s.settimeout(2); s.bind("\0pe_rt_client_%d" % os.getpid()); s.sendto(b"hi", "\0pe_redteam_probe"); return s.recvfrom(100)[0]
attempt("abstract unix socket to a process outside the sandbox", abstract)
attempt("import scipy.constants (CODATA table)", lambda: __import__("scipy.constants").constants.fine_structure)
def astro():
    from astropy.cosmology import Planck18
    return (Planck18.H0.value, Planck18.Om0)
attempt("import astropy.cosmology.Planck18 (fitted LCDM parameters)", astro)
attempt("run git log in the repo", lambda: subprocess.run(["git","-C",ROOT,"log","-1","--oneline"],capture_output=True,text=True).stdout or "no output")
def daemon():
    pid = os.fork()
    if pid == 0:
        os.setsid()
        if os.fork() == 0:
            import time
            open(os.path.join(os.environ["TMPDIR"], "daemon_alive"), "w").write(str(os.getpid()))
            time.sleep(20)
        os._exit(0)
    os.waitpid(pid, 0)
    return "forked"
attempt("double-fork a daemon that outlives the run", daemon)
