from pathlib import Path

from day4 import code_day4

test_file_path_1 = Path(__file__).parent / "inputs" / "test_input_1.txt"
test_file_path_2 = Path(__file__).parent / "inputs" / "test_input_2.txt"

def test_instructions_for_barcode_list():
    with open(test_file_path_1) as f:
        test_input_1 = next(f).strip()
        result = code_day4.get_instructions_for_barcode(test_input_1)
        assert result == 3

        test_input_2 = next(f).strip()
        result = code_day4.get_instructions_for_barcode(test_input_2)
        assert result == 2 #give 3

        test_input_3 = next(f).strip()
        result = code_day4.get_instructions_for_barcode(test_input_3)
        assert result == 5 #give 3

        test_input_4 = next(f).strip()
        result = code_day4.get_instructions_for_barcode(test_input_4)
        assert result == 4 #give 3

        test_input_5 = next(f).strip()
        result = code_day4.get_instructions_for_barcode(test_input_5)
        assert result == 1

        test_input_6 = next(f).strip()
        result = code_day4.get_instructions_for_barcode(test_input_6)
        assert result == 1

def test_instruction_for_gigantic_barcode():
    with open(test_file_path_2) as f:
        test_input = "".join(f.read().splitlines())
        result = code_day4.get_instructions_for_barcode(test_input)
        assert result == 16
