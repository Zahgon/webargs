"""Bottle request argument parsing module.

Example: ::

    from bottle import route, run
    from marshmallow import fields
    from webargs.bottleparser import use_args

    hello_args = {"name": fields.Str(load_default="World")}


    @route("/", method="GET", apply=use_args(hello_args))
    def index(args):
        return "Hello " + args["name"]


    if __name__ == "__main__":
        run(debug=True)
"""

import bottle

from webargs import core


class BottleParser(core.Parser[bottle.Request]):
    """Bottle.py request argument parser."""

    def _handle_invalid_json_error(self, error, req, *args, **kwargs):
        raise bottle.HTTPError(
            status=400, body={"json": ["Invalid JSON body."]}, exception=error
        )

    def _raw_load_json(self, req):
        """Read a json payload from the request."""
        pass

    def load_querystring(self, req, schema):
        """Return query params from the request as a MultiDictProxy."""
        pass

    def load_form(self, req, schema):
        """Return form values from the request as a MultiDictProxy."""
        pass

    def load_headers(self, req, schema):
        """Return headers from the request as a MultiDictProxy."""
        pass

    def load_cookies(self, req, schema):
        """Return cookies from the request."""
        pass

    def load_files(self, req, schema):
        """Return files from the request as a MultiDictProxy."""
        pass

    def handle_error(self, error, req, schema, *, error_status_code, error_headers):
        """Handles errors during parsing. Aborts the current request with a
        400 error.
        """
        pass

    def get_default_request(self):
        """Override to use bottle's thread-local request object by default."""
        return bottle.request


parser = BottleParser()
use_args = parser.use_args
use_kwargs = parser.use_kwargs
