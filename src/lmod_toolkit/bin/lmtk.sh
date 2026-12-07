#!/usr/bin/bash

YES=0
NO=1
VERBOSE=$NO
DEBUG=$NO

# enable verbose output if requested
case $1 in
  -v|--verbose)
    VERBOSE=$YES
    ;;
  -d|--debug)
    DEBUG=$YES
    VERBOSE=$YES
    ;;
esac
[[ "${VERBOSE}" -eq $YES ]] && set -x

INSTALL_DIR=___INSTALL_DIR___
CMD=$( basename $0 '.sh' )
OPT="--$CMD"
PYTHON="${INSTALL_DIR}"/.venv/bin/python

$PYTHON -m lmod_toolkit "$OPT" "$@"
