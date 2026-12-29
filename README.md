# Tiny Tapeout tools

Tools used mostly by the Tiny Tapeout GitHub Actions

## Setup

```
pip install -r requirements.txt
pre-commit install
```

On macOS, some third-party libraries are required:

```
brew install libpng qhull cairo
```

## Documentation

* checks that basic fields are present in the info.yaml
* create a PDF data sheet for this one design
* create SVG and PNG renders of the project's GDS

## Reports

* routing & utilisation
* yosys warnings
* standard cell usage and summary

## Configuration

* creates a little TCL shim that tells LibreLane where the source is and the name of the top module
* makes sure the top module is not called 'top'
* if you have LibreLane installed locally, then you can harden the design with --harden

### IHP SG13CMOS5L 7-track

Set `PDK_ROOT` to an IHP Open PDK checkout or overlay that contains the
`sg13cmos5l7t` standard-cell library. Then run these commands from the project
directory with LibreLane installed locally.

```sh
python tt/tt_tool.py --pdk ihp-sg13cmos5l7t --create-user-config
python tt/tt_tool.py --pdk ihp-sg13cmos5l7t --harden --no-docker
python tt/tt_tool.py --pdk ihp-sg13cmos5l7t --create-tt-submission
```

Use `--tech ihp-sg13cmos5l7t` for precheck. For direct LibreLane runs, such as
the chip ROM and the micro tile container, use
`--manual-pdk --pdk ihp-sg13cmos5l --scl sg13cmos5l7t`.
