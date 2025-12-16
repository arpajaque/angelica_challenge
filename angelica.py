
def computePolkadotScore():
    nose = "/\\"
    lips = "~~~~~~"
    pupils = "()"
    polkadot_character = 'O'
    polkadot_count = 0
    nose_row = -1
    lips_row = -1
    lips_start_index = -1
    lips_end_index = -1
    pupils_count = 0

    with open("angelica_ascii.txt", "r", encoding="utf-8") as f:
        # do it in one iteration because of performance
        # constraints: nose has to go before lips and lips has to go before dress -> no mutant :)
        for line_number, line in enumerate(f):
            if pupils in line:
                pupils_count += line.count(pupils)
            # figure out in which line is nose
            if nose_row == -1:
                if nose not in line:
                    continue
                nose_row = line_number
                
            # we are sure that we are under the nose
            if lips_row == -1:
                if lips not in line:
                    continue
                lips_start = line.find(lips)
                print(f"lips_start: {lips_start}")
                lips_end = lips_start + len(lips)
                print(f"lips_end: {lips_end}")
                if line[lips_end] == '~':
                    # if lips, then ~ sequence is over
                    continue
                lips_row = line
                lips_start_index = lips_start
                lips_end_index = lips_end - 1 # position to the last lips character
            
            # lips are found, so we can continue
            number_of_pupils_characters = len(pupils) * pupils_count
            # iterate through characters
            for i, ch in enumerate(line):
                if ch == polkadot_character:
                    if lips_start_index <= i and i <= lips_end_index:
                        polkadot_count += number_of_pupils_characters
                    else:
                        polkadot_count += 1

    return polkadot_count

polkadot_count = computePolkadotScore()
print(f"Count of polkadots {polkadot_count}")
