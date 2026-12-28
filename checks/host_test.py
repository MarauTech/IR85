"""Exercise the PC-side flow without accessing USB. Requires pyserial."""
from pathlib import Path
import sys,unittest,contextlib,io
from types import SimpleNamespace
from unittest.mock import patch,MagicMock
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'firmware'))
import program

class HostTest(unittest.TestCase):
    def run_mock(self,variant,status,chip=b'Chip type: ESP32-D0WD-V3',consent='TAK'):
        device=SimpleNamespace(device='COM7',vid=1,description='test')
        port=MagicMock()
        port.__enter__.return_value.readline.return_value=('TINY85='+str(status)+'\r\n').encode()
        with patch.object(program.list_ports,'comports',return_value=[device]), patch.object(program.serial,'Serial',return_value=port), patch.object(program.subprocess,'run',return_value=SimpleNamespace(stdout=chip,returncode=0)) as run, patch('builtins.input',side_effect=['COM7',consent,'']), patch.object(sys,'argv',['program.py',variant]),contextlib.redirect_stdout(io.StringIO()):
            try:
                result=program.main()
            except SystemExit as exc:
                result=exc.code
        return result,[c.args[0] for c in run.call_args_list]

    def test_state_codes(self):
        for v in ['AB','C']:
            for status in range(5):
                result,cmd=self.run_mock(v,status)
                self.assertEqual(result==0,status in (0,4))
                self.assertIn('load-ram',cmd[1])
                self.assertIn('no-reset' if v=='C' else 'default-reset',cmd[1])

    def test_wrong_chip(self):
        result,cmd=self.run_mock('AB',0,b'Chip type: ESP32-S3')
        self.assertNotEqual(result,0)
        self.assertEqual(len(cmd),1)

    def test_cancel(self):
        result,cmd=self.run_mock('C',0,consent='NIE')
        self.assertNotEqual(result,0)
        self.assertFalse(cmd)

if __name__=='__main__':
    unittest.main()
