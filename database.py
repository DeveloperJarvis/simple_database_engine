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
# database MODULE
# --------------------------------------------------

# --------------------------------------------------
# imports
# --------------------------------------------------
import os
from parser import Parser
from indexer import Indexer
from utils import validate_record
from exceptions import (DuplicateKeyError, 
                        RecordNotFoundError)


# --------------------------------------------------
# simple database
# --------------------------------------------------
class SimpleDatabase:
    def __init__(
            self,
            file_path: str,
            primary_key: str = "id"
        ):
        self.file_path = file_path
        self.primary_key = primary_key
        self.records = []
        self.indexer = Indexer(primary_key)

        if os.path.exists(file_path):
            self._load()
        else:
            self._save()
    
    def _load(self):
        with open(self.file_path, "r") as f:
            self.records = Parser.deserialize(f.read())
        self.indexer.build(self.records)
    
    def _save(self):
        with open(self.file_path, "w") as f:
            f.write(Parser.serialize(self.records))
    
    # --------------- CRUD ---------------

    def create(self, record: dict):
        validate_record(record, self.primary_key)
        key = record[self.primary_key]

        if self.indexer.get_position(key) is not None:
            raise DuplicateKeyError(
                f"Duplicate key: {key}"
            )
        
        self.records.append(record)
        self.indexer.add(record, len(self.records) - 1)
        self._save()
    
    def read(self, filter_fn=None):
        if not filter_fn:
            return list(self.records)
        
        results = []
        for record in self.records:
            try:
                if filter_fn(record):
                    results.append(record)
            except TypeError:
                # Skip records with incompatible types
                continue
        
        return results
    
    def update(self, filter_fn, updates: dict):
        updated = False
        for record in self.records:
            if filter_fn(record):
                record.update(updates)
                updated = True
        
        if not updated:
            raise RecordNotFoundError(
                "No matching record found"
            )

        self.indexer.build(self.records)
        self._save()
    
    def delete(self, filter_fn):
        original_len = len(self.records)
        self.records = [r for r in self.records
                        if not filter_fn(r)]
        
        if len(self.records) == original_len:
            raise RecordNotFoundError(
                "No matching record found"
            )
        
        self.indexer.build(self.records)
        self._save()
