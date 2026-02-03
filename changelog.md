# Change Log:

## Version 1.0.0

- Implemented sounds, replacing the default, computer generated tones.

- Completed all core features, thus achieving 1.0.0 milestone.

- Changed the License to GNU GPL v2 or later.

## Version 0.2.2:

- Fixed the bug of the add-on beeping while typing. It should beep while reading to inform about capital letters, but there should be no beeps while typing anymore.

## Version 0.2.1:

- Fixed the bug of name not displaying in the addon store within NVDA.
- Standardized the build file.

## Version 0.2.0:

- Added a command to turn Uppercase Alert on or off again. You can turn it off or on by NVDA key + shift + u.
- The state of the add-on will now persist. Meaning if you turn Uppercase Alert off and restart NVDA again, it will remain off and vice versa.

## Version 0.1.1:

- Fixed the multiple capital letters not beeping in one line issue.
- The beeps while typing still remain.


## Version 0.1.0:

Uppercase Alert has achieved following objectives in the initial version:

- It beeps when capital letters are detected.
- It does not beep when there are no capital letters in the line.

There are a few bugs:

- It is beeping while typing, which is an unintended behavior.
- It is not beeping when there are more than one capital letters in the line, which is the intended behavior.