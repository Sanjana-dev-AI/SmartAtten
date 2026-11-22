import streamlit as st

from src.ui.base_layout import style_background_dashboard, style_base_layout

from src.components.header import header_dashboard
from src.components.footer import footer_dashboard
from PIL import Image
import numpy as np
from src.pipelines.face_pipeline import predict_attendance, get_face_embeddings, train_classifier
from src.pipelines.voice_pipeline import get_voice_embedding
from src.database.db import get_all_students, create_student, get_student_subjects, get_student_attendance, unenroll_student_to_subject
import time

from src.components.dialog_enroll import enroll_dialog
from src.components.subject_card import subject_card

def student_dashboard():
    student_data = st.session_state.student_data
    student_id = student_data['student_id']
    c1, c2 = st.columns(2, vertical_alignment='center', gap='xxlarge')
    with c1:
        header_dashboard()
    with c2:
        st.subheader(f"""Welcome, {student_data['name']} """)
        if st.button("Logout", type='secondary', key='loginbackbtn', shortcut="control+backspace"):
            st.session_state['is_logged_in'] = False
            del st.session_state.student_data 
            st.rerun()


    st.space()
    st.markdown(
        """
        <style>
            .stApp .st-key-student_enrolled_subjects_heading h2,
            .stApp .st-key-student_enroll_subject_button button {
                color: #000000 !important;
            }
        </style>
        """,
        unsafe_allow_html=True,
    )

    c1, c2 =st.columns(2)
    with c1:
        with st.container(key="student_enrolled_subjects_heading"):
            st.header('Your Enrolled Subjects')
    with c2:
        if st.button('Enroll in Subject', type='primary', width='stretch', key="student_enroll_subject_button"):
            enroll_dialog()


    st.divider()


    with st.spinner('Loading your enrolled subjects..'):
        subjects = get_student_subjects(student_id)
        logs = get_student_attendance(student_id)

    stats_map = {}

    for log in logs:
        sid = log['subject_id']

        if sid not in stats_map:
            stats_map[sid] = {"total":0, "attended": 0}

        stats_map[sid]['total'] +=1

        if log.get('is_present'):
            stats_map[sid]['attended'] += 1


    cols = st.columns(2)
    for i, sub_node in enumerate(subjects):
        sub = sub_node['subjects']
        sid = sub['subject_id']


        stats = stats_map.get(sid,{"total":0, "attended": 0} )
        def unenroll_button():
                if st.button("Unenroll from tihs course", type='tertiary', width='stretch', icon=':material/delete_forever:'):
                    unenroll_student_to_subject(student_id, sid)
                    st.toast(f"Unenrolled from {sub['name']} successfully!")
                    st.rerun()

        with cols[i % 2]:

            subject_card(
                name = sub['name'],
                code =sub['subject'],
                section = sub['section'],
                stats = [
                    ('📅', 'Total', stats['total']),
                    ('✅', 'Attended', stats['attended']),
                ],
                footer_callback=unenroll_button
            )
    footer_dashboard()


def student_screen():


    style_background_dashboard()
    style_base_layout()


    if "student_data" in st.session_state:
        student_dashboard()
        return
    
    c1, c2 = st.columns(2, vertical_alignment='center', gap='xxlarge')
    with c1:
        header_dashboard()
    with c2:
        if st.button("Go back to Home", type='secondary', key='loginbackbtn', shortcut="control+backspace"):
            st.session_state['login_type'] = None
            st.rerun()

    st.markdown(
        """
        <style>
            .stApp {
                background: #FFE4EF !important;
            }
            .stApp .st-key-student_faceid_heading h2 {
                color: #000000 !important;
            }
            .stApp .st-key-student_faceid_camera_mode button,
            .stApp .st-key-student_faceid_camera_mode button:hover,
            .stApp .st-key-student_faceid_camera_mode button:focus,
            .stApp .st-key-student_faceid_camera_mode button:active,
            .stApp .st-key-student_faceid_gallery_mode button,
            .stApp .st-key-student_faceid_gallery_mode button:hover,
            .stApp .st-key-student_faceid_gallery_mode button:focus,
            .stApp .st-key-student_faceid_gallery_mode button:active {
                background-color: #5865F2 !important;
                color: #000000 !important;
            }
        </style>
        """,
        unsafe_allow_html=True,
    )
    with st.container(key="student_faceid_heading"):
        st.header('Login using FaceID', text_alignment='center')
    st.space()
    st.space()
    
    show_registration = False
    if "student_faceid_input_mode" not in st.session_state:
        st.session_state.student_faceid_input_mode = "camera"

    camera_col, gallery_col = st.columns(2)
    with camera_col:
        camera_type = "primary" if st.session_state.student_faceid_input_mode == "camera" else "tertiary"
        if st.button("Camera", type=camera_type, width="stretch", key="student_faceid_camera_mode"):
            st.session_state.student_faceid_input_mode = "camera"

    with gallery_col:
        gallery_type = "primary" if st.session_state.student_faceid_input_mode == "gallery" else "tertiary"
        if st.button("Gallery", type=gallery_type, width="stretch", key="student_faceid_gallery_mode"):
            st.session_state.student_faceid_input_mode = "gallery"

    if st.session_state.student_faceid_input_mode == "camera":
        st.caption("On mobile, tap the switch-camera icon to use the rear camera.")
        photo_source = st.camera_input("Position your face in the center")
    else:
        photo_source = st.file_uploader(
            "Choose a face photo from your gallery",
            type=["jpg", "jpeg", "png"],
            key="student_faceid_gallery_upload",
        )

    if photo_source:
        img = np.ascontiguousarray(
            np.asarray(Image.open(photo_source).convert('RGB'), dtype=np.uint8)
        )

        with st.spinner('AI is scanning..'):
            detected, all_ids, num_faces = predict_attendance(img)

            if num_faces == 0:
                st.warning('Face not found!')
            elif num_faces >1:
                st.warning('Multiple faces found')
            else:
                if detected:
                    student_id = list(detected.keys())[0]
                    all_students = get_all_students()
                    student = next((s for s in all_students if s['student_id']==student_id), None)

                    if student:
                        st.session_state.is_logged_in = True
                        st.session_state.user_role = 'student'
                        st.session_state.student_data = student
                        st.toast(f"Welcome Back {student['name']}")
                        time.sleep(1)
                        st.rerun()
                else:
                    st.info('Face not recognized! You might be a new student!')
                    show_registration = True
    if show_registration:
        st.markdown(
            """
            <style>
                .stApp .st-key-student_new_profile_registration h2,
                .stApp .st-key-student_new_profile_registration h3,
                .stApp .st-key-student_new_profile_registration [data-testid="stWidgetLabel"] p {
                    color: #000000 !important;
                }
            </style>
            """,
            unsafe_allow_html=True,
        )
        with st.container(border=True, key="student_new_profile_registration"):
            st.header('Register new Profile')
            new_name = st.text_input("Enter your name", placeholder='Sanjanaa')

            st.subheader('Optional : Voice Enrollment')
            st.info("Enroll your for voice only attendance")


            audio_data = None

            try:
                audio_data = st.audio_input('Record a short phrase like I am present, My name is Akash.')
            except Exception:
                st.error('Audio Data failed!')

            if st.button('Create Account', type='primary'):
                if new_name:
                    with st.spinner('Creating profile..'):
                        encodings= get_face_embeddings(img)
                        if encodings:
                            face_emb = encodings[0].tolist()

                            voice_emb = None
                            if audio_data:
                                voice_emb = get_voice_embedding(audio_data.read())

                            response_data = create_student(new_name, face_embedding=face_emb, voice_embedding=voice_emb)

                            if response_data:
                                train_classifier()
                                st.session_state.is_logged_in = True
                                st.session_state.user_role = 'student'
                                st.session_state.student_data = response_data[0]
                                st.toast(f'Profile Created! Hi {new_name}!')
                                time.sleep(1)
                                st.rerun()
                        else:
                            st.error('Couldnt capture your facial features for registration')

                else:
                    st.warning('Please enter your name!')


        
    footer_dashboard()