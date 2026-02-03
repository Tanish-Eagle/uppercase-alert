# uppercase-alert
# Uppercase Alert, an add-on to make text editing easier.

This is Uppercase Alert, an add-on for NVDA screen reader. It plays a sound upon detecting a capital letter in a line, providing a good feedback for the user to evaluate the text and edit it as appropriate.

## The problem:

Blind users navigate text by using up or down arrow keys. This is how you move line-by-line. It is faster than going through one word at a time, or navigating character-by-character.

But this way of navigating has an issue. The screen reader simply reads the entire line, it does not tell you whether it has capital letters or not. A user lacking sight will not be able to detect the wrong capitalization.

- This could have grave consequences. A well done piece of text will be derided, all because it has capitals missing on the right places.

- A piece of code may not work properly, because the blind coder has not written it with correct capitalization.

## The solution:

Uppercase Alert, the add-on for NVDA screen reader, solves this exact problem.

- It plays a sound upon detecting a capital letter in a line.

- It plays multiple chimes based on the number of capital letters in a line, such as a different tone for 2 capital letters, 3 capital letters, beyond 3 capital letters, etc.

- This way, the user is better informed about the text they are editing.

- There is no beeps or chimes while typing. These are suppressed while the user is writing.

## How to use it?

Simply install it on the NVDA screen reader, and then turn it on by using the command Shift plus NVDA Key plus u.

Once Uppercase Alert is on, NVDA will announce "Uppercase Alert on".

Then you can go to a file where your text is located, either a piece of code, or general text in the English language.

Start reading by pressing up or down arrow keys. You will hear different tones based on the capital letters present within a line.

Once you are done editing your text, you can use Shift plus NVDA Key plus u to turn it off. NVDA will announce "Uppercase Alert off".

## Where does Uppercase Alert work?

It works in any control area where you have the option to edit text. This means word processors such as Microsoft Word, code editors such as Visual Studio Code, Notepad, and even browser fields where you can write text.

Where it does not work however, are web pages. Web browsers use a different way to expose their accessibility features, NVDA handles them differently internally. The add-on is unable to cooperate with the different logic within NVDA for web pages in a web browser.

So that is the only application it won't work on.

You might have a situation where you are reading a book online, and it may contain some code. You might need to replicate it for yourself, so you can execute it and understand its effects. But as I mentioned earlier, without Uppercase Alert, you might end up typing the code incorrectly, thus you might face errors.

But since this code is in an online book, it is outside of the scope of Uppercase Alert. So you could copy the code on something like Notepad, and then type it in your actual file where you have decided to keep the source code.

This way, you will get the advantage of Uppercase Alert and its features, and capital-related mistakes will be reduced.

## License Information:

Versions prior to 1.0.0 were released under the MIT License.

Starting from version 1.0.0, this project is licensed under the GNU GPL v2 (or later).