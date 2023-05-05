# Gitlab Collaboration Assignment

This repository holds various programming practice drills (taken from Code
Grinder). Follow the assignment instructions in Canvas to create, implement, and
merge issues to collaboratively complete the drills with your team.

Once you have correctly implemented a drill problem (ensuring that your solution
passes the relevant tests), you should commit your changes in `git` then submit
a merge request on GitLab (https://gitlab2450.cs.dixie.edu). Someone in your
group should review your changes and merge your request if the relevant tests
pass.

## Function Descriptions/Instructions

When creating issues in gitlab for the drills, use the following problem
descriptions.

### `for_loops.py`

`find_char`: Given two string parameters, word and char, implement the function
so that it returns a list comprised of all the indexes where the parameter char
can be found in the parameter word.

### `lists.py`

`common_end`: Given 2 arrays of ints, a and b, return True if they have the same
first element or they have the same last element. Both arrays will be length 1
or more.

`laststring`: In this exercise, your function will receive 1 parameter, a list
of strings. The function will return the last string from the list.

`middlelist`: In this exercise, your function will receive 3 parameters, a list
and two integers.  The function will return the slice of the list starting from
the first index, and going to, but not including, the second index.

`centered_average`: Return the "centered" average of a list of integers, which
we'll say is the mean average of the values, except ignoring the largest and
smallest values in the list. If there are multiple copies of the smallest value,
ignore just one copy, and likewise for the largest value. Use integer division
to produce the final average. You may assume that the list is length 3 or more.

`count_evens`: Return the number of even integers in the given list. Note: the %
"mod" operator computes the remainder, e.g. 5 % 2 is 1.

### `logic.py`

`squirrel_play`: The squirrels in Palo Alto spend most of the day playing. In
particular, they play if the temperature is between 60 and 90 (inclusive).
Unless it is summer, then the upper limit is 100 instead of 90. Given an integer
temperature and a boolean `is_summer`, return `True` if the squirrels play and
`False` otherwise.

`date_fashion`: You and your date are trying to get a table at a restaurant. The
parameter "you" is the stylishness of your clothes, in the range 0..10, and
"date" is the stylishness of your date's clothes. The result getting the table
is encoded as an int value with 0=no, 1=maybe, 2=yes. If either of you is very
stylish, 8 or more, then the result is 2 (yes). With the exception that if
either of you has style of 2 or less, then the result is 0 (no). Otherwise the
result is 1 (maybe).

### `randrange.py`

`rand_range_param`: In this exercise your function will receive two parameters,
and return a random number between `x` and up to but not including `y`.

### `strings.py`

`without_end`: Write a function that receives one string as a parameter, return
a new string without the first and last char, so "Hello" yields "ell". The
string length will be at least 2.

`partstring2`: In this exercise, your function will receive 3 parameters, a
string and two integers.  The function will return the slice of the string
starting from the index of the first number and going to the end. It will step
through the string using the second number.

`in1to10`: Write a function that receives a number n as a parameter, return True
if n is in the range 1..10, inclusive. Unless "outsideMode" is True, in which
case return True if the number is less or equal to 1, or greater or equal to 10.

`missing_char`: In this exercise, your function will receive two parameters. The
first is a string, and the second is an index into the string.  The function
returns a copy of the string without the character at the index specified.

`first_two`: Given a string, return the string made of its first two chars, so
the String "Hello" yields "He". If the string is shorter than length 2, return
whatever there is, so "X" yields "X", and the empty string "" yields the empty
string "".

`cat_dog`: This function recieves a string parameter.  It will check if the
substrings `cat` and `dog` appear the same number of times in the string.  It
returns a boolean value indicating if they are the same or not.
