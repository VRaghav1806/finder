# Friend Location Tracker

A simple web app that allows friends to share their real-time locations with each other.

## Setup

1. Install dependencies:
   ```
   pip install -r requirements.txt
   ```

2. Get a Google Maps API key:
   - Go to Google Cloud Console
   - Enable Maps JavaScript API
   - Create an API key
   - Replace `YOUR_API_KEY` in `templates/index.html`

3. Run the app:
   ```
   python app.py
   ```

4. Open `http://localhost:5000` in your browser

## Usage

1. Enter your name
2. Click "Share My Location" to share your current location
3. Click "Refresh Friends" to see other friends' locations
4. Locations auto-refresh every 30 seconds

## Features

- Real-time location sharing
- Interactive map with markers
- Friend list display
- Automatic location updates
- Mobile-friendly interface

## Note

For production use, consider adding:
- User authentication
- Privacy controls
- Location history
- Push notifications