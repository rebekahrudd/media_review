# README for Media Review Program

This project started in 2024, though there was not a complete year of media data
available until 2025.

## Overview

This program takes in a text file and iterartes through the text file and looks
for different keyword to show which media type was used, and writes all the
media to a completed list. 

There are four categories of media that this program will evaluate are 
1. Books listened to
2. Books read
3. Movies watched
4. TV Show episodes wated
5. Extra media

## Process

### Input

The input text file must be named `media_review_2025.txt`. This will become more
usable and programmable in future updates. In order for the program to correctly
evaluate the text data these are the keywords that must be present for the media
to be correctly sorted into each media category.
1. "Book:", "listen"
2. "Book:", "read"
3. "Movie:"
4. "TV Show:"
5. "Extra:"

### Output

The name of the output file will be `evaluated_media.txt`. This will also become
programmable by the user in the future. This file will included a completed list
of books listended to, book read, movies watched, tv shows watched, and extra
media. If one of these categories is empty it will just show that there are no
media in that section. 

#### No Media Example

```txt
Books Listened to:
Total books listened to: 0

Books Read:
Total books read: 0
```

## Additional Information

If you have multiple of the exactly the same names within one media type then
the number will show the first number this name appeared at, rather than the
correct number of the media at the second media location

```txt
1. Name
2. Ame
3. Mena
4. Enam
2. Ame
6. Amne
```

As you can see both 2. and where number 5. would be have the same number because
the name is the same.

## Formatting

The formatting of the code and file was done using the Prettier program.

## Coming Soon

currently this porgram is hardcoded to accept a text file with an exact name and
exports a file with and exact name. One update to be made will remove some of
the hard coded code available here and this will be updated. In addition, the
user will be able to enter what key words they want the programs to look for and
waht they want the file for the data is written to to be named. (Adding this
code to js and then putting it on my website would be another fun idea.)

(
outstanding tasks:
- connect this to github
- .ignore my .txt file
- make a demo .txt file
)