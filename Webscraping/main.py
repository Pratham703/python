from bs4 import BeautifulSoup
with open('home.html','r') as html_file:
    content = html_file.read()
    soup = BeautifulSoup(content,'lxml')
    #print(soup.prettify())
    # course_html_tags = soup.find_all('h5')
    # for courses in course_html_tags:
    #     print(courses.text)
    course_cards = soup.find_all('div',class_='card')
    for courses in course_cards:
        # print(courses.h5)
        course_taken = courses.h5.text
        course_price = courses.a.text.split()[-1]
        print(course_taken,f"for {course_price}")
    