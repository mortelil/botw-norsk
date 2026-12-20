import struct
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'patcher'))
from euformat import Format


class EUFormatTests(unittest.TestCase):
    def test_utf16_and_embedded_control_payload(self):
        # A price variable contains a UTF-16 string and zero bytes in its payload.
        for order, prefix, codec in [('big', '>', 'utf-16-be'), ('little', '<', 'utf-16-le')]:
            with self.subTest(order=order):
                fmt = Format(order)
                payload = 'ShopTradePrice\0'.encode(codec)
                code = struct.pack(prefix + '4H', 14, 2, 18, len(payload)) + payload
                raw = 'Pris: '.encode(codec) + code + ' rupier. ÆØÅ æøå'.encode(codec) + b'\0\0'
                text, codes = fmt.split(raw)
                self.assertEqual(text, 'Pris: ⟦1⟧ rupier. ÆØÅ æøå')
                self.assertEqual(codes, [code])
                self.assertEqual(fmt.encode(text, codes), raw)
                for invalid in ('Pris', '⟦2⟧', '⟦1⟧⟦1⟧', '⟦1⟧\0'):
                    with self.assertRaises(ValueError):
                        fmt.encode(invalid, codes)

    def test_sections_after_text_survive_size_change(self):
        for order, prefix in [('big', '>'), ('little', '<')]:
            with self.subTest(order=order):
                fmt = Format(order)
                header = bytearray(32)
                header[:8] = b'MsgStdBn'
                header[8:10] = fmt.bom
                header[12] = 1
                header[14:16] = struct.pack(prefix + 'H', 2)
                def section(tag, payload):
                    block = tag + struct.pack(prefix + 'I', len(payload)) + bytes(8) + payload
                    return block + b'\xab' * (-len(block) % 16)
                original = header + section(b'TXT2', struct.pack(prefix + '2I', 1, 8) + b'\0\0') + section(b'ATR1', b'preserve me')
                struct.pack_into(prefix + 'I', original, 18, len(original))
                changed = fmt.message(bytes(original), ['Lang norsk tekst æøå'.encode(fmt.codec) + b'\0\0'])
                sections = list(fmt.sections(changed))
                self.assertEqual(sections[1][0], b'ATR1')
                self.assertEqual(sections[1][2], b'preserve me')
                self.assertEqual(struct.unpack_from(prefix + 'I', sections[0][2], 4)[0], 8)
                other = Format('little' if order == 'big' else 'big')
                with self.assertRaises(ValueError):
                    list(other.sections(changed))

    def test_truncated_control_rejected(self):
        for order, prefix in [('big', '>'), ('little', '<')]:
            fmt = Format(order)
            raw = struct.pack(prefix + '4H', 14, 2, 18, 200) + b'\0\0'
            with self.assertRaises(ValueError):
                fmt.split(raw)


if __name__ == '__main__':
    unittest.main()
