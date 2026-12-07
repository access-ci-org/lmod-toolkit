import datetime
import gzip
import importlib
import json
import logging
import re
import time

from pathlib import Path
from textwrap import dedent

import lmod_toolkit as lmtk

logr = logging.getLogger( __name__)


__all__ = [
    'go',
]

data_functions = [
    'lmod_spider',
    'lmod_ext_attrs',
]


def go():
    args = lmtk.cli.get_args()
    lmtk_metadata = lmtk.metadata.as_dict()
    lmod_config_data = lmtk.lmod_config.as_dict()
    for resource_definition in lmtk.config.iter_resources():
        for pymod_name in data_functions:
            pymod = importlib.import_module( f"lmod_toolkit.{pymod_name}" )
            data_to_publish = {
                'resource': resource_definition,
                'lmod_toolkit': lmtk.metadata.as_dict(),
                'manifest': { 'data_type': pymod_name },
                'payload': pymod.as_dict(),
                }
            outfn = write_to_local_file(
                data=data_to_publish,
                resource=mk_clean_resource( resource_definition ),
                datatype=pymod_name
                )
            logr.info( f'Wrote {pymod_name} data to file {outfn}' )
            if not args.dryrun:
                upload_http(
                    data=data_to_publish,
                    about=mk_about( resource_definition ),
                    topic=pymod_name
                    )
                logr.info( f'Published {pymod_name} data to http endpoint' )


def mk_clean_resource( resource_def ):
    about = mk_about( resource_def )
    only_ascii = about.replace( ':', '-' )
    return only_ascii


def mk_about( resource_def ):
    simple_chars = re.sub(
        r"[^A-Za-z0-9.:_-]",
        "",
        str( resource_def )
        )
    return simple_chars


def write_to_local_file( data: dict, resource: str, datatype: str) -> Path:
    # make output filename
    ts = int( time.time() )
    timestamp = datetime.datetime.fromtimestamp( ts, tz=datetime.timezone.utc )
    fn_ts = timestamp.strftime( '%F_%T%z' )
    outfile = lmtk.metadata.data_dir / f"{fn_ts}.{resource}-{datatype}"

    # write data
    with outfile.open( mode='w', encoding='utf-8' ) as fh:
        json.dump( data, fh, default=str )

    return outfile


def upload_http( data: dict, about: str, topic: str ) -> None:
    ''' Compress and upload json data to a web API via HTTP.
        See also: https://github.com/andylytical/jira-tools/blob/main/web_api.py
    '''
    # gzip compress the contents
    gzdata = gzip.compress( json.dumps( data, default=str ).encode('utf-8') )

    # pass it off to api_post
    # params are values to add to the URL, like in a GET request
    params = {
        'about': about,
        'topic': topic,
        }
    lmtk.http.api_post_gzip( data=gzdata, params=params )
