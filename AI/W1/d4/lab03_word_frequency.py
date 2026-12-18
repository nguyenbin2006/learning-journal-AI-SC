# Yêu cầu: 
# Chuyển chuỗi text thành List bằng split().
# [ ] Khởi tạo Dictionary word_frequency rỗng.
# [ ] Sử dụng for để duyệt từng từ.
# [ ] Đếm số lần xuất hiện của mỗi từ.
# [ ] Tính tổng số từ trong văn bản.
# [ ] Tính số lượng từ khác nhau.
# [ ] Tìm từ xuất hiện nhiều nhất và tần suất của nó.
# [ ] In toàn bộ kết quả.

text = "python ai python security ai python"
words = text.split()
word_frequency = {}
total_words = len(words)
unique_words = len(word_frequency)
most_frequent_word = max(word_frequency, key=word_frequency.get)
for word in words:
    if word in word_frequency:
        word_frequency[word] += 1
    else:   
        word_frequency[word] = 1

print(f"Words: {words}")
print(f"Total words: {total_words}")
print(f"Unique words: {unique_words}")
print(f"Word frequency: {word_frequency}")
print(f"Most frequent word: '{most_frequent_word}' with frequency: {word_frequency[most_frequent_word]}")