import mediapipe as mp
import cv2
import streamlit as st
import time
import sqlite3




def run():
    global pic
    mp_hands=mp.solutions.hands
    hands=mp_hands.Hands(max_num_hands=2)
    draw_utils=mp.solutions.drawing_utils

    cap=cv2.VideoCapture(0)

    while True:
        success,frame=cap.read()

        if not success:
            break
        frame=cv2.flip(frame,1)
        cv2.imshow('CAMERA',frame)
        frameRGB=cv2.cvtColor(frame,cv2.COLOR_BGR2RGB)

        result=hands.process(frameRGB)

        finger_count=0
        finger_pos_win=0
        if result.multi_hand_landmarks:
            for hand in result.multi_hand_landmarks:
                draw_utils.draw_landmarks(frame,hand,mp_hands.HAND_CONNECTIONS)
                landmarks=hand.landmark
                finger_tips=[4,8,12,16,20]

                for i in finger_tips:
                    if i==4:
                        if landmarks[i].x<landmarks[i-1].x:
                            finger_count+=1

                        
                    else:
                        if landmarks[i].y<landmarks[i-1].y:
                            finger_count+=1

                for i in finger_tips:
                    if i==4 :
                        if landmarks[i].x>landmarks[i-2].x : finger_pos_win+=1
                    else:
                        if i==8 or i==12:
                            if landmarks[i].y<landmarks[i-2].y : finger_pos_win+=1
                        else:
                            if landmarks[i].y>landmarks[i-2].y : finger_pos_win+=1



                if finger_count==0:
                    cap.release()
                    cv2.destroyAllWindows()
                    
                
                if finger_pos_win==5:
                    conn=sqlite3.connect('database.db')
                    cursor=conn.cursor()
                    x=cursor.execute('select max(id) from num').fetchone()[0]
                    
                    file=f'./image/pic{x+1}.png'
                    cv2.imwrite(file,frame)
                    cursor.execute('insert into num default values')
                    conn.commit()
                    conn.close()
                    time.sleep(3)
                
#                if abs(landmarks[4].y - landmarks[8].y)<0.05:
#                    pygame.mixer.music.play()

        cv2.putText(frame,str(finger_count), (50,100) ,cv2.FONT_HERSHEY_PLAIN,3,(0,225,0),3)

        cv2.putText(frame,str(finger_pos_win), (50,150) ,cv2.FONT_HERSHEY_PLAIN,3,(100,225,0),3)


        cv2.imshow('CAMERA',frame)
        cv2.waitKey(1)

    cap.release()
    cv2.destroyAllWindows()





st.title('this app made with mediapipe')
if st.button('RUN'):
    run()