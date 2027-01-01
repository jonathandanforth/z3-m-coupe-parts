export DISPLAY=:98; cd /tmp; for i in 1 2 3; do python3 vw.py "$@" && break; done
