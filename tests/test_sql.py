from __future__ import annotations

import glob
import os
from typing import TYPE_CHECKING

import pytest
import yaml

import papis.config

if TYPE_CHECKING:
    from papis.testing import TemporaryLibrary


@pytest.mark.skipif(os.name == "nt", reason="encoding is incorrect on windows")
@pytest.mark.library_setup(populate=False)
def test_simple(tmp_library: TemporaryLibrary) -> None:
    from papis_zotero.sql import add_from_sql

    sqlpath = os.path.join(os.path.dirname(__file__), "resources", "sql")
    papis.config.set("add-folder-name", "{doc[author]}")
    add_from_sql(sqlpath)

    folders = os.listdir(tmp_library.libdir)
    assert len(folders) == 5
    assert len(glob.glob(tmp_library.libdir + "/**/*.pdf")) == 4

    from papis.document import from_data, from_folder

    doc = from_folder(
        os.path.join(
            tmp_library.libdir,
            "svard-magnus-and-nordstrom-jan"
            )
        )

    from papis.yaml import Loader

    info_name = os.path.join(os.path.dirname(__file__), "resources", "sql_out.yaml")
    with open(info_name, encoding="utf-8") as fd:
        data = yaml.load(fd, Loader=Loader)
        expected_doc = from_data(data)

    assert expected_doc["author"] == doc["author"]

    # FIXME: currently fails on windows
    # assert doc.get_files()
