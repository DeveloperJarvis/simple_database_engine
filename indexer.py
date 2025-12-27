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
# indexer MODULE
# --------------------------------------------------

# --------------------------------------------------
# imports
# --------------------------------------------------


# --------------------------------------------------
# indexer
# --------------------------------------------------
class Indexer:
    def __init__(self, key: str):
        self.key = key
        self.index = {}
    
    def build(self, records):
        self.index.clear()
        for pos, record in enumerate(records):
            self.index[record[self.key]] = pos
        
    def get_position(self, value):
        return self.index.get(value)

    def add(self, record, position):
        self.index[record[self.key]] = position
    
    def remove(self, value):
        self.index.pop(value, None)
