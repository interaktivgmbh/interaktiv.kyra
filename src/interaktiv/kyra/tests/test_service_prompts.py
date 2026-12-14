import unittest
from typing import Any, Dict
from unittest.mock import MagicMock, patch

from interaktiv.kyra.services.prompts import PromptsGet
from interaktiv.kyra.testing import INTERAKTIV_KYRA_FUNCTIONAL_TESTING
from Products.Five.browser import BrowserView
from plone.app.testing import TEST_USER_ID, setRoles


class PromptsGetView(PromptsGet, BrowserView):
    """ The service class as plone:service registers it """


@patch('interaktiv.kyra.api.base.APIBase._get_token', MagicMock(return_value='test-token'))
class TestPromptsGetService(unittest.TestCase):
    layer = INTERAKTIV_KYRA_FUNCTIONAL_TESTING

    def setUp(self):
        self.portal = self.layer['portal']
        self.request = self.layer['request']
        setRoles(self.portal, TEST_USER_ID, ['Manager'])

    def _reply_with_form(self, form: Dict[str, Any]) -> MagicMock:
        self.request.form = form
        with patch('interaktiv.kyra.api.prompts.Prompts.list') as mock_list:
            mock_list.return_value = {'prompts': [], 'total': 0}
            PromptsGetView(self.portal, self.request).reply()
        return mock_list

    def test_reply__no_params(self):
        # do it
        mock_list = self._reply_with_form({})

        # postcondition
        mock_list.assert_called_once_with(1, 100)

    def test_reply__valid_params(self):
        # do it
        mock_list = self._reply_with_form({'page': '2', 'size': '50'})

        # postcondition
        mock_list.assert_called_once_with(2, 50)

    def test_reply__size_at_maximum(self):
        # do it
        mock_list = self._reply_with_form({'page': '1', 'size': '100'})

        # postcondition
        mock_list.assert_called_once_with(1, 100)

    def test_reply__empty_params(self):
        # do it
        mock_list = self._reply_with_form({'page': '', 'size': ''})

        # postcondition
        mock_list.assert_called_once_with(1, 100)

    def test_reply__non_numeric_params(self):
        # do it
        mock_list = self._reply_with_form({'page': 'abc', 'size': 'xyz'})

        # postcondition
        mock_list.assert_called_once_with(1, 100)

    def test_reply__size_above_maximum(self):
        # do it
        mock_list = self._reply_with_form({'size': '100000'})

        # postcondition
        mock_list.assert_called_once_with(1, 100)

    def test_reply__values_below_minimum(self):
        # do it
        mock_list = self._reply_with_form({'page': '0', 'size': '0'})

        # postcondition
        mock_list.assert_called_once_with(1, 100)

    def test_reply__repeated_params(self):
        # do it
        mock_list = self._reply_with_form({'page': ['1', '2'], 'size': ['10', '20']})

        # postcondition
        mock_list.assert_called_once_with(1, 100)
