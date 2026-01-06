"""Evalute my media review"""

import re

# Open a file and organize it based on books listened to, 
# books read, movies watched, tv shows and other media


open_file = open('media_review_2025.txt', "r")

# all list categories
book_listened = []
book_read = []
movie_watched = []
tv_show_watched = []
other_media = []

for line in open_file:
    # print(line.strip())
    # print(line, "line_end")

    # if ":" in line:
    if ":" and "(" and ")" in line:
        # print(line)

        # iterate through media
        if "Book:" and "listen" in line:
            editted_line = line.replace("Book:", "")
            result = re.sub(r"\(.*?\)", "", editted_line).strip()
            if len(result) < 100:
                book_listened.append(result)

        elif "Book:" and "read" in line:
            editted_line = line.replace("Book:", "")
            result = re.sub(r"\(.*?\)", "", editted_line).strip()
            if len(result) < 100:
                book_read.append(result)
            # book_read.append(result)

        elif "Movie:" in line:
            editted_line = line.replace("Movie:", "")
            result = re.sub(r"\(.*?\)", "", editted_line).strip()
            # if len(result) < 100:
            #     book_read.append(result)
            movie_watched.append(result)

        elif "TV Show:" in line:
            editted_line = line.replace("TV Show:", "")
            result = re.sub(r"\(.*?\)", "", editted_line).strip()
            # if len(result) < 100:
            #     book_read.append(result)
            tv_show_watched.append(result)

        elif "Extra:" in line:
            # editted_line = line.replace("Book:", "")
            result = re.sub(r"\(.*?\)", "", line).strip()
            # if len(result) < 100:
            #     other_media.append(result)
            other_media.append(result)

print(movie_watched)
print(tv_show_watched)
print(other_media)

# print("Books Listened to:")
# for i in book_listened:
#     # print(i)
#     print(book_listened.index(i), ". ", i)
# # print("List of books listened to: ", book_listened)
# print("Total books listened to: ", len(book_listened))

# print("Books Read:")
# for i in book_read:
#     # print(i)
#     print(book_read.index(i), ". ", i)
# # print("List of books listened to: ", book_listened)
# print("Total books read: ", len(book_read))



# Open the file in write mode ('w')
with open('evaluated_media.txt', 'w') as file:
    # Use the .write() method to add content

    # Books listened to
    file.write("Books Listened to:"+"\n")
    for i in book_listened:
        book_name = f"{book_listened.index(i)+1}. {i}"+"\n"
        file.write(book_name)
    file.write(f"Total books listened to: {len(book_listened)}"+"\n"+"\n")

    # Books read
    file.write("Books Read:"+'\n')
    for i in book_read:
        book_name = f"{book_read.index(i)+1}. {i}"+"\n"
        file.write(book_name)
    file.write(f"Total books read: {len(book_read)}"+"\n"+"\n")

    # Movies watched
    file.write("Movies watched:"+'\n')
    for i in movie_watched:
        book_name = f"{movie_watched.index(i)+1}. {i}"+"\n"
        file.write(book_name)
    file.write(f"Total movies watched: {len(movie_watched)}"+"\n"+"\n")

    # TV Shows watched
    file.write("TV Shows watched:"+'\n')
    for i in tv_show_watched:
        book_name = f"{tv_show_watched.index(i)+1}. {i}"+"\n"
        file.write(book_name)
    file.write(f"Total TV Show episodes watched: {len(tv_show_watched)}"+"\n"+"\n")

    # Other Media
    file.write("Other Media:"+'\n')
    for i in other_media:
        book_name = f"{other_media.index(i)+1}. {i}"+"\n"
        file.write(book_name)
    file.write(f"Other media consumed: {len(other_media)}"+"\n"+"\n")