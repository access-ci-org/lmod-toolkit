# Interact with the ACCESS OPS API
import logging
# import netrc
import pprint
import functools
import requests
import requests.exceptions

import lmod_toolkit as lmtk


logr = logging.getLogger(__name__)


@functools.cache
def get_session():
    return requests.Session()


# def get_netrc():
#     key = 'netrc'
#     if key not in resources:
#         n = netrc.netrc()
#         server = get_server()
#         (login, account, password) = n.authenticators( server )
#         resources['login'] = login
#         resources['account'] = account
#         resources['password'] = password
#         resources[key] = n
#     return resources[key]


# def get_account():
#     key = 'account'
#     if key not in resources:
#         get_netrc()
#     return resources[key]


# get_api_key = get_account


# def get_http_headers():
#     key = 'httpheaders'
#     if key not in resources:
#         cfg = get_config()
#         headers = { key: val for key, val in cfg.items('http_headers') }
#         resources[key] = headers
#     return resources[key]


def api_go( method: str, **kw ):
    host = lmtk.config.server['host']
    path = lmtk.config.server['path']
    url = f'https://{host}/{path}'
    # headers = get_http_headers()
    # if 'headers' in kw:
    #     kw['headers'].update( headers )
    # else:
    #     kw['headers'] = headers
    # kw['headers']['XA-API-KEY'] = get_api_key()
    logr.debug( f'{method}, {url}, {pprint.pformat(kw)}' )
    r = get_session().request( method, url, **kw )
    logr.debug(f'RETURN CODE .. {r}' )
    r.raise_for_status()
    return r


def api_post_gzip( data, **kw):
    headers = {
        "Content-Type": "application/json"
        "Content-Encoding": "gzip"
        }
    return api_go( method='POST', data=data, headers=headers, **kw )


# def api_put( path, data ):
#     headers = { "Content-Type": "application/json" }
#     return api_go( 'PUT', path, json=data, headers=headers )
