#!/usr/bin/env python3
"""Executable for the Earth Engine command line interface.

This executable starts a Python Cmd instance to receive and process command
line input entered by the user. If the executable is invoked with some
command line arguments, the Cmd is launched in the one-off mode, where
the provided arguments are processed as a single command after which the
program is terminated. Otherwise, this executable will launch the Cmd in the
interactive (looping) mode, where the user will be able to run multiple
commands as in a typical terminal program.
"""

import argparse
import sys

import ee
from ee.cli import commands
from ee.cli import utils

_EARTH_LOGO = (
    '          \x1b[38;2;167;207;251m\u2584\x1b[38;2;166;207;250m\u2588\x1b[3'
    '8;2;167;208;250m\u2588\x1b[38;2;166;207;250m\u2588\x1b[38;2;139;188;249m'
    '\u2588\x1b[38;2;134;185;249m\u2588\u2588\u2584\x1b[0m\n'
    '      \x1b[38;2;166;205;250m\u2584\x1b[38;2;167;208;251m\u2584\x1b[38;2;'
    '167;208;250m\u2588\x1b[38;2;168;209;251m\u2588\u2588\u2588\u2588\x1b[38;'
    '2;167;208;251m\u2588\x1b[38;2;139;188;249m\u2588\x1b[38;2;134;185;249m'
    '\u2588\u2588\u2588\u2588\u2588\u2584\x1b[38;2;135;185;249m\u2584\x1b[0m'
    '\n'
    '   \x1b[38;2;167;207;251m\u2584\x1b[38;2;167;208;250m\u2588\x1b[38;2;168'
    ';208;251m\u2588\x1b[38;2;168;209;251m\u2588\u2588\u2588\u2588\u2588\x1b['
    '38;2;168;208;251m\u2588\x1b[38;2;171;210;251m\u2588\x1b[38;2;172;210;251'
    'm\u2588\x1b[38;2;148;194;250m\u2588\x1b[38;2;142;190;250m\u2588\x1b[38;2'
    ';137;187;249m\u2588\x1b[38;2;134;185;249m\u2588\u2588\u2588\u2588\u2588'
    '\u2588\u2588\u2584\x1b[0m\n'
    ' \x1b[38;2;166;206;250m\u2588\x1b[38;2;168;208;251m\u2588\x1b[38;2;168;2'
    '09;251m\u2588\u2588\u2588\u2588\x1b[38;2;168;208;251m\u2588\x1b[38;2;161'
    ';204;250m\u2588\x1b[38;2;149;196;250m\u2588\x1b[38;2;140;190;250m\u2588'
    '\x1b[38;2;137;187;249m\u2588\x1b[38;2;144;192;250m\u2588\x1b[38;2;158;20'
    '1;250m\u2588\x1b[38;2;180;214;252m\u2588\x1b[38;2;194;224;252m\u2588\x1b'
    '[38;2;192;223;252m\u2588\x1b[38;2;184;218;252m\u2588\x1b[38;2;170;209;25'
    '1m\u2588\x1b[38;2;150;195;250m\u2588\x1b[38;2;136;186;249m\u2588\x1b[38;'
    '2;134;185;249m\u2588\u2588\u2588\u2588\u2588\u2588\x1b[0m\n'
    '\x1b[38;2;166;206;250m\u2588\x1b[38;2;168;209;251m\u2588\u2588\u2588'
    '\u2588\u2588\x1b[38;2;158;202;250m\u2588\x1b[38;2;141;190;250m\u2588\x1b'
    '[38;2;134;185;249m\u2588\u2588\u2588\u2588\u2588\x1b[38;2;132;183;249m'
    '\u2588\x1b[38;2;128;182;249m\u2588\x1b[38;2;142;190;250m\u2588\x1b[38;2;'
    '180;215;252m\u2588\x1b[38;2;195;225;252m\u2588\u2588\u2588\x1b[38;2;185;'
    '218;252m\u2588\x1b[38;2;156;199;250m\u2588\x1b[38;2;134;186;249m\u2588'
    '\x1b[38;2;134;185;249m\u2588\u2588\u2588\u2588\u2588\x1b[0m\n'
    '\x1b[38;2;167;208;250m\u2588\x1b[38;2;168;209;251m\u2588\u2588\u2588'
    '\u2588\x1b[38;2;159;197;250m\u2588\x1b[38;2;150;178;249m\u2588\x1b[38;2;'
    '150;172;249m\u2588\x1b[38;2;146;169;248m\u2588\x1b[38;2;138;167;248m'
    '\u2588\x1b[38;2;133;171;248m\u2588\x1b[38;2;133;180;249m\u2588\x1b[38;2;'
    '134;185;249m\u2588\x1b[38;2;132;183;249m\u2588\x1b[38;2;128;181;249m'
    '\u2588\x1b[38;2;126;179;249m\u2588\x1b[38;2;126;178;249m\u2588\x1b[38;2;'
    '156;199;250m\u2588\x1b[38;2;187;220;252m\u2588\x1b[38;2;194;224;252m'
    '\u2588\x1b[38;2;186;220;252m\u2588\x1b[38;2;154;196;250m\u2588\x1b[38;2;'
    '122;176;248m\u2588\x1b[38;2;134;184;249m\u2588\x1b[38;2;134;185;249m'
    '\u2588\u2588\u2588\u2588\x1b[0m\n'
    '\x1b[38;2;167;208;250m\u2588\x1b[38;2;168;209;251m\u2588\u2588\u2588\x1b'
    '[38;2;168;202;250m\u2588\x1b[38;2;168;170;249m\u2588\x1b[38;2;166;167;24'
    '9m\u2588\x1b[38;2;157;164;249m\u2588\x1b[38;2;149;161;248m\u2588\x1b[38;'
    '2;139;157;248m\u2588\x1b[38;2;130;154;248m\u2588\x1b[38;2;122;152;248m'
    '\u2588\x1b[38;2;122;164;248m\u2588\x1b[38;2;130;180;249m\u2588\x1b[38;2;'
    '128;181;249m\u2588\x1b[38;2;126;179;249m\u2588\x1b[38;2;122;176;249m'
    '\u2588\x1b[38;2;120;174;249m\u2588\x1b[38;2;118;173;249m\u2588\x1b[38;2;'
    '120;173;248m\u2588\x1b[38;2;113;168;248m\u2588\x1b[38;2;108;165;248m'
    '\u2588\x1b[38;2;106;163;248m\u2588\x1b[38;2;126;178;249m\u2588\x1b[38;2;'
    '134;185;249m\u2588\u2588\u2588\u2588\x1b[0m\n'
    '\x1b[38;2;167;208;250m\u2588\x1b[38;2;168;209;251m\u2588\u2588\u2588\x1b'
    '[38;2;168;196;250m\u2588\x1b[38;2;169;168;249m\u2588\x1b[38;2;166;167;24'
    '9m\u2588\x1b[38;2;157;164;249m\u2588\x1b[38;2;149;161;248m\u2588\x1b[38;'
    '2;139;157;248m\u2588\x1b[38;2;130;154;248m\u2588\x1b[38;2;121;151;248m'
    '\u2588\x1b[38;2;112;148;248m\u2588\x1b[38;2;110;153;248m\u2588\x1b[38;2;'
    '124;174;248m\u2588\x1b[38;2;126;179;249m\u2588\x1b[38;2;122;176;249m'
    '\u2588\x1b[38;2;120;174;249m\u2588\x1b[38;2;116;172;249m\u2588\x1b[38;2;'
    '114;169;248m\u2588\x1b[38;2;111;167;248m\u2588\x1b[38;2;108;165;248m'
    '\u2588\x1b[38;2;106;163;248m\u2588\x1b[38;2;121;175;249m\u2588\x1b[38;2;'
    '134;185;249m\u2588\u2588\u2588\u2588\x1b[0m\n'
    '\x1b[38;2;167;208;250m\u2588\x1b[38;2;168;209;251m\u2588\u2588\u2588\x1b'
    '[38;2;168;202;251m\u2588\x1b[38;2;168;170;249m\u2588\x1b[38;2;155;160;24'
    '6m\u2588\x1b[38;2;131;145;240m\u2588\x1b[38;2;123;142;238m\u2588\x1b[38;'
    '2;128;150;244m\u2588\x1b[38;2;130;154;248m\u2588\x1b[38;2;121;151;248m'
    '\u2588\x1b[38;2;112;148;248m\u2588\x1b[38;2;104;145;247m\u2588\x1b[38;2;'
    '98;144;247m\u2588\x1b[38;2;111;164;248m\u2588\x1b[38;2;122;175;249m'
    '\u2588\x1b[38;2;120;174;249m\u2588\x1b[38;2;116;172;249m\u2588\x1b[38;2;'
    '114;169;248m\u2588\x1b[38;2;111;167;248m\u2588\x1b[38;2;108;165;248m'
    '\u2588\x1b[38;2;106;163;248m\u2588\x1b[38;2;126;179;249m\u2588\x1b[38;2;'
    '134;185;249m\u2588\u2588\u2588\u2588\x1b[0m\n'
    '\x1b[38;2;167;208;250m\u2588\x1b[38;2;168;209;251m\u2588\u2588\u2588'
    '\u2588\x1b[38;2;142;176;242m\u2588\x1b[38;2;54;88;212m\u2588\x1b[38;2;45'
    ';80;210m\u2588\u2588\x1b[38;2;48;82;211m\u2588\x1b[38;2;80;112;225m'
    '\u2588\x1b[38;2;116;146;245m\u2588\x1b[38;2;112;148;248m\u2588\x1b[38;2;'
    '104;145;247m\u2588\x1b[38;2;94;140;247m\u2588\x1b[38;2;82;136;247m\u2588'
    '\x1b[38;2;82;139;248m\u2588\x1b[38;2;97;152;248m\u2588\x1b[38;2;104;160;'
    '248m\u2588\u2588\x1b[38;2;101;156;248m\u2588\x1b[38;2;92;149;248m\u2588'
    '\x1b[38;2;116;168;248m\u2588\x1b[38;2;134;184;249m\u2588\x1b[38;2;134;18'
    '5;249m\u2588\u2588\u2588\u2588\x1b[0m\n'
    '\x1b[38;2;166;206;250m\u2588\x1b[38;2;169;210;251m\u2588\x1b[38;2;174;21'
    '2;251m\u2588\x1b[38;2;181;216;252m\u2588\x1b[38;2;188;221;252m\u2588\x1b'
    '[38;2;194;224;252m\u2588\x1b[38;2;159;191;242m\u2588\x1b[38;2;83;117;220'
    'm\u2588\x1b[38;2;48;82;210m\u2588\x1b[38;2;45;80;210m\u2588\u2588\x1b[38'
    ';2;58;93;216m\u2588\x1b[38;2;94;130;236m\u2588\x1b[38;2;104;144;246m'
    '\u2588\x1b[38;2;94;140;247m\u2588\x1b[38;2;82;136;247m\u2588\x1b[38;2;75'
    ';132;247m\u2588\x1b[38;2;74;132;247m\u2588\u2588\x1b[38;2;75;132;247m'
    '\u2588\x1b[38;2;98;150;248m\u2588\x1b[38;2;158;196;250m\u2588\x1b[38;2;1'
    '94;224;252m\u2588\x1b[38;2;184;218;252m\u2588\x1b[38;2;168;207;250m'
    '\u2588\x1b[38;2;152;196;250m\u2588\x1b[38;2;138;188;249m\u2588\x1b[38;2;'
    '134;185;249m\u2588\x1b[0m\n'
    ' \x1b[38;2;186;217;250m\u2588\x1b[38;2;194;224;252m\u2588\x1b[38;2;195;2'
    '25;252m\u2588\u2588\u2588\u2588\x1b[38;2;194;224;252m\u2588\x1b[38;2;170'
    ';200;245m\u2588\x1b[38;2;120;154;231m\u2588\x1b[38;2;82;116;220m\u2588'
    '\x1b[38;2;60;95;214m\u2588\x1b[38;2;49;84;211m\u2588\x1b[38;2;58;95;217m'
    '\u2588\x1b[38;2;74;116;230m\u2588\x1b[38;2;80;129;240m\u2588\x1b[38;2;86'
    ';140;247m\u2588\x1b[38;2;101;153;248m\u2588\x1b[38;2;130;175;249m\u2588'
    '\x1b[38;2;170;206;251m\u2588\x1b[38;2;194;224;252m\u2588\x1b[38;2;195;22'
    '5;252m\u2588\u2588\u2588\u2588\x1b[38;2;194;224;252m\u2588\x1b[38;2;190;'
    '220;251m\u2588\x1b[0m\n'
    '   \x1b[38;2;191;221;251m\u2580\x1b[38;2;190;220;251m\u2588\x1b[38;2;193'
    ';223;252m\u2588\x1b[38;2;195;225;252m\u2588\u2588\u2588\u2588\u2588\x1b['
    '38;2;193;223;252m\u2588\x1b[38;2;185;216;249m\u2588\x1b[38;2;178;209;248'
    'm\u2588\x1b[38;2;178;209;247m\u2588\x1b[38;2;184;214;249m\u2588\x1b[38;2'
    ';192;223;252m\u2588\x1b[38;2;195;225;252m\u2588\u2588\u2588\u2588\u2588'
    '\x1b[38;2;194;224;252m\u2588\x1b[38;2;192;222;252m\u2588\x1b[38;2;193;22'
    '3;252m\u2580\x1b[0m\n'
    '      \x1b[38;2;185;215;250m\u2580\x1b[38;2;192;222;251m\u2580\x1b[38;2;'
    '191;221;251m\u2588\x1b[38;2;194;224;252m\u2588\x1b[38;2;195;225;252m'
    '\u2588\u2588\u2588\u2588\u2588\u2588\u2588\u2588\x1b[38;2;194;224;252m'
    '\u2588\x1b[38;2;193;223;252m\u2588\u2580\x1b[38;2;189;220;251m\u2580\x1b'
    '[0m\n'
    '          \x1b[38;2;190;220;251m\u2580\u2588\x1b[38;2;192;222;252m\u2588'
    '\u2588\u2588\x1b[38;2;192;223;252m\u2588\x1b[38;2;191;222;251m\u2588\x1b'
    '[38;2;192;222;251m\u2580\x1b[0m'
)


class CommandDispatcher(commands.Dispatcher):
  name: str = 'main'
  COMMANDS = commands.EXTERNAL_COMMANDS


def _run_command(*argv):
  """Runs an eecli command."""
  del argv  # Unused

  # Set the program name to 'earthengine' for proper help text display.
  parser = argparse.ArgumentParser(
      prog='earthengine', description='Earth Engine Command Line Interface.')
  parser.add_argument(
      '--ee_config', help='Path to the earthengine configuration file. '
      'Defaults to "~/%s".' % utils.DEFAULT_EE_CONFIG_FILE_RELATIVE)
  parser.add_argument(
      '--service_account_file', help='Path to a service account credentials '
      'file. Overrides any ee_config if specified.')
  parser.add_argument(
      '--project',
      help='Specifies a Google Cloud Platform Project id to override the call.',
      dest='project_override')
  version = ee.__version__
  parser.add_argument(
      '--version', action='version', version=f'%(prog)s {version}'
  )
  parser.add_argument(
      '--logo',
      default=True,
      action=argparse.BooleanOptionalAction,
      help='Show the Earth Engine logo on startup.',
  )

  dispatcher = CommandDispatcher(parser)

  # Print the list of commands if the user supplied no arguments at all.
  if len(sys.argv) == 1:
    parser.print_help()
    return

  args = parser.parse_args()
  if args.logo:
    print(_EARTH_LOGO, file=sys.stderr)
  config = utils.CommandLineConfig(
      config_file=args.ee_config,
      service_account_file=args.service_account_file,
      project_override=args.project_override,
  )

  # Catch EEException errors, which wrap server-side Earth Engine
  # errors, and print the error message without the irrelevant local
  # stack trace. (Individual commands may also catch EEException if
  # they want to be able to continue despite errors.)
  try:
    dispatcher.run(args, config)
  except ee.EEException as e:
    print(e)
    sys.exit(1)


def _get_tensorflow():
  try:
    # pylint: disable=g-import-not-at-top
    import tensorflow.compat.v1 as tf
    return tf
  except ImportError:
    return None
  except TypeError:
    # The installed version of the protobuf package is incompatible with
    # Tensorflow. A type error is thrown when trying to generate proto
    # descriptors. Reinstalling Tensorflow should fix any dep versioning issues.
    return None


def main():
  tf_module = _get_tensorflow()
  if tf_module:
    # We need InitGoogle initialization since TensorFlow expects it.
    tf_module.app.run(_run_command, argv=sys.argv[:1])
  else:
    _run_command()


if __name__ == '__main__':
  main()
