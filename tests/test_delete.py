# --------------------------------------------------
# -*- Python -*- Compatibility Header
#
# Copyright (C) 2023 Developer Jarvis (Pen Name)
#
# This file is part of the simple_database_engine Library. This library is free
# software; you can redistribute it and/or modify it under the
# terms of the GNU General Public License as published by the
# Free Software Foundation; either version 3, or (at your option)
# any later version.
#
# This program is distributed in the hope that it will be useful,
# but WITHOUT ANY WARRANTY; without even the implied warranty of
# MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the
# GNU General Public License for more details.
#
# You should have received a copy of the GNU General Public License
# along with this program. If not, see <https://www.gnu.org/licenses/>.
#
# SPDX-License-Identifier: GPL-3.0-or-later
#
# simple_database_engine - Implement CRUD operations over a structured text file.
#                       Skills: parsing, indexing, file design
#
# Author: Developer Jarvis (Pen Name)
# Contact: https://github.com/DeveloperJarvis
#
# --------------------------------------------------

# --------------------------------------------------
# test_delete MODULE
# --------------------------------------------------

# --------------------------------------------------
# imports
# --------------------------------------------------
import unittest
import os
from database import SimpleDatabase
from exceptions import RecordNotFoundError


# --------------------------------------------------
# test delete
# --------------------------------------------------
class TestDelete(unittest.TestCase):
    def setUp(self):
        self.db_file = os.path.join("data", "test_db.json")
        if os.path.exists(self.db_file):
            os.remove(self.db_file)
        self.db = SimpleDatabase(self.db_file)
        self.db.create({"id": 1})
        self.db.create({"id": 2})
    
    def test_delete(self):
        self.db.delete(lambda r: r["id"] == 1)
        self.assertEqual(len(self.db.read()), 1)
    
    def test_delete_missing(self):
        with self.assertRaises(RecordNotFoundError):
            self.db.delete(lambda r: r["id"] == 99)
