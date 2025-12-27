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
# test_read MODULE
# --------------------------------------------------

# --------------------------------------------------
# imports
# --------------------------------------------------
import unittest
import os
from database import SimpleDatabase


# --------------------------------------------------
# test read
# --------------------------------------------------
class TestRead(unittest.TestCase):
    def setUp(self):
        self.db_file = os.path.join("data", "test_db.json")
        if os.path.exists(self.db_file):
            os.remove(self.db_file)
        self.db = SimpleDatabase(self.db_file)
        self.db.create({"id": 1, "age": "20"})
        self.db.create({"id": 2, "age": "30"})
    
    def test_read_all(self):
        self.assertEqual(len(self.db.read()), 2)
    
    def test_filtered_read(self):
        result = self.db.read(lambda r: int(r["age"]) > 25)
        self.assertEqual(len(result), 1)
