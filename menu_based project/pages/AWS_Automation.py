import streamlit as st
import cv2
from cvzone.HandTrackingModule import HandDetector
import boto3

st.title("🖐️ Hand Gesture Controlled EC2 Launcher & Terminator")

AWS_REGION = "ap-south-1"
AWS_PROFILE = "default"  # Change if you used a different profile

# Create a session using AWS CLI profile
session = boto3.Session(profile_name=AWS_PROFILE, region_name=AWS_REGION)

# ------------------------------- EC2 Launch ------------------------------- #
def launch_os(num):
    try:
        myec2 = session.resource("ec2")
        myec2.create_instances(
            InstanceType="t2.micro",
            ImageId="ami-0d54604676873b4ec",
            MinCount=num,
            MaxCount=num
        )
        st.success(f"Launched {num} EC2 instance(s)!")
    except Exception as e:
        st.error(f"Error launching EC2 instances: {e}")

# ------------------------------- EC2 Terminate ------------------------------- #
def terminate_all_instances():
    try:
        ec2 = session.client("ec2")
        response = ec2.describe_instances(
            Filters=[{'Name': 'instance-state-name', 'Values': ['running']}]
        )
        instance_ids = [
            instance['InstanceId']
            for reservation in response['Reservations']
            for instance in reservation['Instances']
        ]
        if instance_ids:
            ec2.terminate_instances(InstanceIds=instance_ids)
            st.success(f"Terminated instances: {', '.join(instance_ids)}")
        else:
            st.info("No running EC2 instances found.")
    except Exception as e:
        st.error(f"Error terminating instances: {e}")

# ------------------------------- Webcam Capture ------------------------------- #
def capture_image():
    cap = cv2.VideoCapture(0)
    if not cap.isOpened():
        st.error("Webcam not detected!")
        return None
    ret, frame = cap.read()
    cap.release()
    if not ret:
        st.error("Failed to capture image.")
        return None
    return frame

# ------------------------------- Main Streamlit App ------------------------------- #
if st.button("📷 Capture Photo and Detect Gesture"):
    photo = capture_image()
    if photo is not None:
        st.image(photo, channels="BGR", caption="Captured Image")
        hand_detector = HandDetector(detectionCon=0.8, maxHands=1)
        hands, img = hand_detector.findHands(photo)
        if hands:
            my_hand = hands[0]
            my_finger_up = hand_detector.fingersUp(my_hand)
            st.info(f"Detected fingers: {my_finger_up}")
            if my_finger_up == [1, 1, 1, 1, 1]:
                launch_os(5)
            elif my_finger_up == [0, 1, 1, 0, 0]:
                launch_os(2)
            elif my_finger_up == [0, 1, 1, 1, 0]:
                launch_os(3)
            elif my_finger_up == [0, 1, 1, 1, 1]:
                launch_os(4)
            elif my_finger_up == [0, 1, 0, 0, 0]:
                launch_os(1)
            else:
                st.warning(f"Unrecognized gesture: {my_finger_up}")
        else:
            st.warning("No hand detected in the image.")

st.markdown("---")
if st.button("🛑 Terminate All EC2 Instances"):
    terminate_all_instances()
