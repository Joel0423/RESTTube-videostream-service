# Video Streaming Microservice API Documentation

## 1. List User's Videos
**GET** `/users/{user_id}/videos`
- **Description:** List all videos uploaded by a specific user.
- **Path Parameter:**
  - `user_id` (int): ID of the user
- **Response:** Array of video metadata objects

## 2. Get Video Metadata
**GET** `/videos/{video_id}`
- **Description:** Get metadata for a specific video, including uploader info.
- **Path Parameter:**
  - `video_id` (int): ID of the video
- **Response:** Video metadata object

## 3. Stream/Download Video
**GET** `/videos/{video_id}/stream`
- **Description:** Stream or download the video file.
- **Path Parameter:**
  - `video_id` (int): ID of the video
- **Response:** Video file (streamed)

## 4. Update Video Metadata
**PUT** `/videos/{video_id}`
- **Description:** Update metadata (title, description) for a video.
- **Path Parameter:**
  - `video_id` (int): ID of the video
- **Body Parameters (form or query):**
  - `title` (str, optional): New title
  - `description` (str, optional): New description
- **Response:** Success message

## 5. Delete Video
**DELETE** `/videos/{video_id}`
- **Description:** Delete a video, its file, thumbnail, and cascade delete comments.
- **Path Parameter:**
  - `video_id` (int): ID of the video
- **Response:** Success message

## 6. Get Video Thumbnail
**GET** `/videos/{video_id}/thumbnail`
- **Description:** Get the thumbnail image for a video.
- **Path Parameter:**
  - `video_id` (int): ID of the video
- **Response:** Image file (JPEG)

## 7. Upload Video
**POST** `/videos/upload`
- **Description:** Upload a new video file. Generates a thumbnail and stores metadata.
- **Form Data: only for the file**
  - `user_id` (int): ID of the uploader
  - `file` (UploadFile): Video file
  - `title` (str, optional): Title of the video
  - `description` (str, optional): Description of the video
- **Response:** Video ID and success message

## 8. Get all Videos

**GET** `/videos`
- **Description:** Get all videos
- **Response:** Video metadata object

## 9. Delete All Videos for a User

**DELETE** `/users/{user_id}/videos`
- **Description:** Delete all videos for a user, including files, thumbnails, and cascade delete comments.
- **Path Parameter:**
  - `user_id` (int): ID of the user
- **Response:** Success message with count of deleted videos
---
All responses are in JSON except for streaming and image endpoints.
