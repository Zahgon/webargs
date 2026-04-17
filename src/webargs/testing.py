"""Utilities for testing. Includes a base test class
for testing parsers.

.. warning::

    Methods and functions in this module may change without
    warning and without a major version change.
"""

import pytest
import webtest

from webargs.core import json


class CommonTestCase:
    """Base test class that defines test methods for common functionality across all
    parsers. Subclasses must define `create_app`, which returns a WSGI-like app.
    """

    def create_app(self):
        """Return a WSGI app"""
        raise NotImplementedError("Must define create_app()")

    def create_testapp(self, app):
        pass

    def before_create_app(self):
        pass

    def after_create_app(self):
        pass

    @pytest.fixture(scope="class")
    def testapp(self):
        pass

    def test_parse_querystring_args(self, testapp):
        pass

    def test_parse_form(self, testapp):
        pass

    def test_parse_json(self, testapp):
        pass

    def test_parse_json_missing(self, testapp):
        pass

    def test_parse_json_or_form(self, testapp):
        pass

    def test_parse_querystring_default(self, testapp):
        pass

    def test_parse_json_with_charset(self, testapp):
        pass

    def test_parse_json_with_vendor_media_type(self, testapp):
        pass

    def test_parse_ignore_extra_data(self, testapp):
        pass

    def test_parse_json_empty(self, testapp):
        pass

    def test_parse_json_error_unexpected_int(self, testapp):
        pass

    def test_parse_json_error_unexpected_list(self, testapp):
        pass

    def test_parse_json_many_schema_invalid_input(self, testapp):
        pass

    def test_parse_json_many_schema(self, testapp):
        pass

    def test_parse_json_many_schema_error_malformed_data(self, testapp):
        pass

    def test_parsing_form_default(self, testapp):
        pass

    def test_parse_querystring_multiple(self, testapp):
        pass

    # test that passing a single value parses correctly
    # on parsers like falconparser, where there is no native MultiDict type,
    # this verifies the usage of MultiDictProxy to ensure that single values
    # are "listified"
    def test_parse_querystring_multiple_single_value(self, testapp):
        pass

    def test_parse_form_multiple(self, testapp):
        pass

    def test_parse_json_list(self, testapp):
        pass

    def test_parse_json_list_error_malformed_data(self, testapp):
        pass

    def test_parse_json_with_nonascii_chars(self, testapp):
        pass

    # https://github.com/marshmallow-code/webargs/issues/427
    def test_parse_json_with_nonutf8_chars(self, testapp):
        pass

    def test_validation_error_returns_422_response(self, testapp):
        pass

    def test_user_validation_error_returns_422_response_by_default(self, testapp):
        pass

    def test_use_args_decorator(self, testapp):
        pass

    def test_use_args_with_path_param(self, testapp):
        pass

    def test_use_args_with_validation(self, testapp):
        pass

    def test_use_kwargs_decorator(self, testapp):
        pass

    def test_use_kwargs_with_path_param(self, testapp):
        pass

    def test_parsing_headers(self, testapp):
        pass

    def test_parsing_cookies(self, testapp):
        pass

    def test_parse_nested_json(self, testapp):
        pass

    def test_parse_nested_many_json(self, testapp):
        pass

    # Regression test for https://github.com/marshmallow-code/webargs/issues/120
    def test_parse_nested_many_missing(self, testapp):
        pass

    def test_parse_files(self, testapp):
        pass

    # https://github.com/sloria/webargs/pull/297
    def test_empty_json(self, testapp):
        pass

    # https://github.com/sloria/webargs/pull/297
    def test_empty_json_with_headers(self, testapp):
        pass

    # https://github.com/sloria/webargs/issues/329
    def test_invalid_json(self, testapp):
        pass

    @pytest.mark.parametrize(
        ("path", "payload", "content_type"),
        [
            (
                "/echo_json",
                json.dumps({"name": "foo"}),
                "application/x-www-form-urlencoded",
            ),
            ("/echo_form", {"name": "foo"}, "application/json"),
        ],
    )
    def test_content_type_mismatch(self, testapp, path, payload, content_type):
        pass
