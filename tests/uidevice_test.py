# Copyright 2023 Google Inc.
#
# Licensed under the Apache License, Version 2.0 (the "License");
# you may not use this file except in compliance with the License.
# You may obtain a copy of the License at
#
#     http://www.apache.org/licenses/LICENSE-2.0
#
# Unless required by applicable law or agreed to in writing, software
# distributed under the License is distributed on an "AS IS" BASIS,
# WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
# See the License for the specific language governing permissions and
# limitations under the License.

import unittest
from unittest import mock

from snippet_uiautomator import uidevice
from snippet_uiautomator import constants

class UiDeviceTest(unittest.TestCase):

  def setUp(self):
    self.mock_ui = mock.MagicMock()
    self.device = uidevice.UiDevice(self.mock_ui)

  def test_inject_multi_touch_with_point_objects(self):
    paths = [
        [constants.Point(100, 200), constants.Point(110, 210)],
        [constants.Point(300, 400), constants.Point(310, 410)]
    ]
    self.device.inject_multi_touch(paths)
    expected_json_paths = [
        [{'x': 100, 'y': 200}, {'x': 110, 'y': 210}],
        [{'x': 300, 'y': 400}, {'x': 310, 'y': 410}]
    ]
    self.mock_ui.injectMultiTouch.assert_called_once_with(expected_json_paths)

  def test_inject_multi_touch_with_dicts(self):
    paths = [
        [{'x': 100, 'y': 200, 'pressure': 0.5}, {'x': 110, 'y': 210}],
        [{'x': 300, 'y': 400}, {'x': 310, 'y': 410, 'size': 0.8}]
    ]
    self.device.inject_multi_touch(paths)
    self.mock_ui.injectMultiTouch.assert_called_once_with(paths)

if __name__ == '__main__':
  unittest.main()
