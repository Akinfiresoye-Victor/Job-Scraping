#library used for web scraping
from bs4 import BeautifulSoup
#used so we can get somethings from the webpages
import requests
import time

#Basic prompting message
print('Put some skills youre not familiar with')
unfamiliar_skill= input('>')
print(f'Filtering Out {unfamiliar_skill}...')


#a function that does the main python job scraping
def find_job():
    #getting all the html content from the webpage
    html_text= requests.get('https://www.freshersworld.com/python-developer-jobs/1515235').text
    #using beautiful soup to read the html content from that webpage
    soup= BeautifulSoup(html_text, 'lxml')
    #getting all the jobs from the webpage provided above by using the class they all possess
    jobs=soup.find_all('div', class_='col-md-12 col-lg-12 col-xs-12 padding-none job-container jobs-on-hover top_space')
    #looping through both the index and each jobs 
    for index, job in enumerate(jobs):
        date_posted=job.find('span', class_='ago-text').text
        #filtering our job search by the time it was posted so it wont be outdated
        if "1" in date_posted or "2" in date_posted or "3" in date_posted:
            company_name= job.find('h3', class_='latest-jobs-title font-16 margin-none inline-block company-name').text
            link_to_website = job['job_display_url']
            skills= job.find('span', class_='seo_title').text
            #if your skill isnt part of the listed skill above it would filter it
            if unfamiliar_skill not in skills:
                #creating a file we can to save all the data were getting
                with open(f'posts/{index}.txt', 'w') as f:
                    f.write(f'Company Name: {company_name}\nRequired Skills: {skills}\n{date_posted}\n More Info: {link_to_website}')
                print(f"File saved as {index}.txt")
                
#this makes sure the program runs efficiently
if __name__== '__main__':
    while True:
        find_job()
        time_wait=10
        print(f'Waiting {time_wait} minuites...')
        time.sleep(time_wait * 60)