# load OpenFOAM v2412 (micromamba create -p /opt/of -c conda-forge openfoam=2412)
export CONDA_PREFIX=/opt/of PATH=/opt/of/bin:$PATH; unset WM_PROJECT_DIR
. /opt/of/etc/conda/activate.d/openfoam_activate.sh
