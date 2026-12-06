# Interact with the ACCESS OPS API
import functools
import logging
import netrc
import pprint
import requests

import lmod_toolkit as lmtk

logr = logging.getLogger( __name__ )


@functools.cache
def get_session():
    s = requests.Session()
    s.trust_env = False #disable netrc lookup in requests
    return s

@functools.cache
def get_netrc():
    n = netrc.netrc()
    host = lmtk.config.server['host']
    (login, account, password) = n.authenticators( host )
    return {
        'login': login,
        'account': account,
        'password': password,
        }



def get_account():
    return get_netrc()['account']

get_api_token = get_account



def api_go( method: str, **kw ):
    host = lmtk.config.server['host']
    path = lmtk.config.server['path']
    url = f'https://{host}/{path}'
    headers = {
        'Authorization': f'Basic {get_api_token()}'
        }
    if 'headers' in kw:
        kw['headers'].update( headers )
    else:
        kw['headers'] = headers
    logr.debug( f'{method}, {url}, {pprint.pformat(kw)}' )
    r = get_session().request( method, url, **kw )
    logr.debug(f'RETURN CODE .. {r}' )
    r.raise_for_status()
    return r


def api_post_gzip( data, **kw):
    headers = {
        "Content-Type": "application/json",
        "Content-Encoding": "gzip",
        }
    return api_go( method='POST', data=data, headers=headers, **kw )
