import streamlit as st
import pickle
import pandas as pd

# Load saved model files
courses_dict = pickle.load(open('courses_dict.pkl', 'rb'))
courses = pd.DataFrame(courses_dict)
similarity = pickle.load(open('similarity.pkl', 'rb'))

def recommend(course):
    course_index = courses[courses['Course Name'] == course].index[0]
    distances = similarity[course_index]
    courses_list = sorted(list(enumerate(distances)), reverse=True, key=lambda x: x[1])[1:6]
    
    rec_names = []
    rec_urls = []
    rec_levels = []
    rec_ratings = []
    
    for i in courses_list:
        row = courses.iloc[i[0]]
        rec_names.append(row['Course Name'])
        rec_urls.append(row['Course URL'])
        rec_levels.append(row['Difficulty Level'])
        rec_ratings.append(row['Course Rating'])
        
    return rec_names, rec_urls, rec_levels, rec_ratings

# Page UI setup
st.set_page_config(page_title="AI Course Recommender", page_icon="🎓", layout="wide")
st.title("🎓 AI-Powered Course & Skill Path Recommender")
st.write("Select a course you enjoyed or completed to discover the top 5 next best courses for your career path.")

selected_course = st.selectbox(
    "Choose a course:",
    courses['Course Name'].values
)

if st.button("Recommend Courses"):
    names, urls, levels, ratings = recommend(selected_course)
    st.subheader("Top 5 Recommended Courses:")
    
    cols = st.columns(5)
    for idx in range(5):
        with cols[idx]:
            st.markdown(f"**{names[idx]}**")
            st.caption(f"Level: {levels[idx]}")
            st.caption(f"Rating: ⭐ {ratings[idx]}")
            st.link_button("Open Course", urls[idx])