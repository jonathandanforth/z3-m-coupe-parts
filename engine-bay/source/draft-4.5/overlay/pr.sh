export DISPLAY=:98; cd work; for i in 1 2 3; do python3 pr.py "$@" && break; done
