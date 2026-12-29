import json
from pathlib import Path

from librelane_utils import librelane_user_config, write_pdk_json
from project import Project
from tech import ASIC_TECH_NAMES, tech_map

PDK = "ihp-sg13cmos5l7t"


def test_7t_config_and_pdk_metadata(tmp_path):
    assert PDK in ASIC_TECH_NAMES
    config = librelane_user_config(PDK, "1x1", "tt_um_test", ["test.v"], f"tech/{PDK}")
    assert config["STD_CELL_LIBRARY"] == "sg13cmos5l7t"
    assert config["RT_MAX_LAYER"] == "Metal4"
    assert config["MAGIC_EXT_USE_GDS"] is True
    assert config["KLAYOUT_CONFLICT_RESOLUTION"] == "OverwriteCell"
    assert (Path(__file__).parent / config["FP_DEF_TEMPLATE"]).is_file()

    process = tmp_path / "ihp-sg13cmos5l"
    process.mkdir()
    (process / "SOURCES").write_text("IHP-Open-PDK 0123abcd\n")
    metadata = tmp_path / "pdk.json"
    write_pdk_json(
        tech_map[PDK],
        {
            "PDK_ROOT": str(tmp_path),
            "PDK": process.name,
            "STD_CELL_LIBRARY": config["STD_CELL_LIBRARY"],
            "meta": {"librelane_version": "3.1.0"},
        },
        str(metadata),
    )
    assert json.loads(metadata.read_text()) == {
        "FLOW_NAME": "LibreLane",
        "FLOW_VERSION": "3.1.0",
        "PDK": "ihp-sg13cmos5l",
        "PDK_SOURCE": "IHP-Open-PDK",
        "PDK_VERSION": "0123abcd",
        "STD_CELL_LIBRARY": "sg13cmos5l7t",
    }


def test_7t_cell_usage_groups_drive_variants_and_counts_unsuffixed_cells(
    tmp_path, capsys
):
    netlist = tmp_path / "runs/wokwi/final/nl/tt_um_test.nl.v"
    netlist.parent.mkdir(parents=True)
    netlist.write_text(
        "\n".join(
            f"  sg13cmos5l7t_{name} cell{index} ();"
            for index, name in enumerate(
                ("nand2_0", "nand2_00", "nand2_2", "tiehi", "tielo", "tap", "antennanp")
            )
        )
    )
    project = Project.__new__(Project)
    project.pdk = PDK
    project.tech = tech_map[PDK]
    project.local_dir = str(tmp_path)
    project.is_user_project = True
    assert project.get_cell_counts_from_gl() == {
        "nand2": 3,
        "tiehi": 1,
        "tielo": 1,
        "tap": 1,
        "antennanp": 1,
    }
    project.summarize(print_cell_category=True, print_cell_summary=True)
    summary = capsys.readouterr().out
    assert "sg13cmos5l7t_nand2_0.html" in summary
    assert "sg13cmos5l7t_tap.html" in summary
    assert "6 total cells (excluding fill and tap cells)" in summary
