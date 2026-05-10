from __future__ import absolute_import, print_function, unicode_literals
from ableton.v3.control_surface import create_control_surface
import _Framework.Capabilities as caps


def get_capabilities():
    return {caps.CONTROLLER_ID_KEY: caps.controller_id(vendor_id=2536,
                                                       product_ids=[49],
                                                       model_name='MIDI Mix'),

            caps.PORTS_KEY: [caps.inport(props=[caps.NOTES_CC, caps.SCRIPT]),
                             caps.outport(props=[caps.NOTES_CC, caps.SCRIPT])]}


def create_instance(c_instance):
    return create_control_surface(c_instance)
