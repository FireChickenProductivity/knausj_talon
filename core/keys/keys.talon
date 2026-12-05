<user.letter>: user.perform_keystroke(letter)
(ship | uppercase) <user.letters> [(lowercase | sunk)]:
    user.insert_formatted(letters, "ALL_CAPS")
<user.symbol_key>: user.perform_keystroke(symbol_key)
spike <user.symbol_key>: user.end_line_with_symbol_and_start_line(symbol_key)
<user.function_key>: user.perform_keystroke(function_key)
<user.special_key>: user.perform_keystroke(special_key)
<user.keypad_key>: user.perform_keystroke(keypad_key)
<user.modifiers> <user.unmodified_key>: user.perform_keystroke("{modifiers}-{unmodified_key}")
# for key combos consisting only of modifiers, eg. `press super`.
press <user.modifiers>: user.perform_keystroke(modifiers)
# for consistency with dictation mode and explicit arrow keys if you need them.
press <user.keys>: user.perform_keystroke(keys)
