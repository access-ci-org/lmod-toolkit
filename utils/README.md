# Quickstart
Note: This will DELETE your current install and make a new fresh install.
That's usually okay, since configs are stored outside of the install dir.

Note: It will NOT delete everything iff LMTK_ALLOW_UPGRADE=yes.

* `curl -o ~/lmtk-quickstart.sh
  https://raw.githubusercontent.com/access-ci-org/lmod-toolkit/refs/heads/main/utils/quickstart.sh`
* Edit the variables at the top as needed
* `bash ~/lmtk-quickstart.sh`


# Update UV installer
* https://github.com/astral-sh/uv/releases
* Look for `Install prebuilt binaries via shell script`
* Look for the `curl` command
* Run that curl command without piping to shell
  * Use `-o uv_installer.sh` to save it to the local file
