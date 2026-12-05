import gzip
import datetime
import importlib
import json
import time

from pathlib import Path
from textwrap import dedent

import lmod_toolkit as lmtk


__all__ = [
    'get_resource_data',
]

data_functions = [
    'lmod_spider',
    'lmod_ext_attrs',
]


def go():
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
            write_to_local_file( data=data_to_publish, datatype=pymod_name )
            upload_http(
                data=data_to_publish,
                about=str( resource_definition ),
                topic=pymod_name
                )


def write_to_local_file( data: dict, datatype: string ) -> Path:
    # make output filename
    ts = int( time.time() )
    timestamp = datetime.datetime.fromtimestamp( ts, tz=datetime.timezone.utc )
    fn_suffix = timestamp.strftime( '%F_%T%z' )
    outfile = lmtk.metadata.data_dir / f"{datatype}.{fn_suffix}"

    # write data
    with outfile.open( mode='w', encoding='utf-8' ) as fh:
        json.dump( data, fh, default=str )

    return outfile


def upload_http( data: dict, about: str, topic: str ) -> None:
    ''' Compress and upload json data to a web API via HTTP.
        See also: https://github.com/andylytical/jira-tools/blob/main/web_api.py
    '''
    # gzip compress the contents
    gzdata = gzip.compress( data )

    # pass it off to api_post
    # params are values to add to the URL, like in a GET request
    params = {
        'about': about,
        'topic': topic,
        }
    lmtk.http.api_post_gzip( data=gzdata, params=params )
