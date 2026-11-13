import io

import lsr.rigs.hamlib_net as hn


class FakeSock:
    def __init__(self, reply: bytes):
        self.reply, self.closed = reply, False

    def makefile(self, *_a, **_k):
        sock = self

        class F(io.BytesIO):
            def write(self, b): return len(b)
            def close(self): sock.closed = True
        return F(self.reply)

    def close(self): self.closed = True


def test_reconnects_after_eof(monkeypatch):
    socks = [FakeSock(b'14550000\n'), FakeSock(b'14551000\n')]     # first answer, then EOF
    monkeypatch.setattr(hn.socket, 'create_connection', lambda *a, **k: socks.pop(0))
    rig = hn.HamlibRig()
    assert rig.cmd('f', 2) == ['14550000']          # EOF while waiting for the 2nd line
    assert rig.sock is None                         # dropped: the next call reconnects
    assert rig.cmd('f') == ['14551000']


def test_io_error_resets_socket(monkeypatch):
    s = FakeSock(b'')
    monkeypatch.setattr(hn.socket, 'create_connection', lambda *a, **k: s)
    rig = hn.HamlibRig()
    try:
        rig.cmd('f')
    except OSError:
        pass
    assert rig.sock is None and s.closed
