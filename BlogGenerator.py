from dotenv import dotenv_values
from openai import OpenAI


config = dotenv_values(".env")
client = OpenAI(api_key = config ["OPENAI_API_KEY"])

def generate_blog_post(paragraph_topic):
    response = client.chat.completions.create(
        model="gpt-3.5-turbo",
        messages=[
            {"role": "system", "content": "You are a helpful assistant that generates blog posts."},
            {"role": "user", "content": f"Write a detailed blog post about {paragraph_topic}."}
        ],
        max_tokens=500,
        temperature=0.3,
    )
    retrive_blog = response.choices[0].message.content.strip()

    return retrive_blog

keep_writing = True

while keep_writing:
    answer = input("Do you want to generate a blog post? (yes/no): ").strip().lower()
    if answer == 'yes':
        paragraph_topic = input("Enter the topic for the blog post: ")
        print(generate_blog_post(paragraph_topic))
    else:
        keep_writing = False