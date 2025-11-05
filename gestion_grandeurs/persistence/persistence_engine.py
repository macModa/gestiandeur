"""
Firebase Persistence Engine
Handles data persistence to Firebase Realtime Database and Firestore.
"""

import json
from datetime import datetime
import pyrebase
import firebase_admin
from firebase_admin import credentials, firestore
import os
from pathlib import Path

# Firebase configuration for Pyrebase (Realtime Database)
firebase_config = {
    "apiKey": "AIzaSyAOhDGvMEiidRc_uObr3Ul0Vb5aU1A2BSA",
    "authDomain": "your-project.firebaseapp.com",
    "databaseURL": "https://your-project-default-rtdb.firebaseio.com",
    "projectId": "your-project-id",
    "storageBucket": "your-project.appspot.com",
    "messagingSenderId": "123456789",
    "appId": "1:123456789:web:abcdef123456"
}

# Initialize Pyrebase for Realtime Database
firebase = None
database = None
db_firestore = None

def initialize_firebase():
    """
    Initialize Firebase connections.
    Call this before using persistence functions.
    """
    global firebase, database, db_firestore
    
    try:
        # Initialize Pyrebase for Realtime Database
        firebase = pyrebase.initialize_app(firebase_config)
        database = firebase.database()
        print("[Firebase] Pyrebase initialized for Realtime Database")
    except Exception as e:
        print(f"[Firebase] Error initializing Pyrebase: {e}")
        print("[Firebase] Using mock database for Realtime DB")
        database = None
    
    try:
        # Initialize Firebase Admin SDK for Firestore
        # Check if credentials file exists
        cred_path = Path(__file__).parent / 'firebase-credentials.json'
        
        if not firebase_admin._apps and cred_path.exists():
            cred = credentials.Certificate(str(cred_path))
            firebase_admin.initialize_app(cred)
            db_firestore = firestore.client()
            print("[Firebase] Firebase Admin SDK initialized for Firestore")
        elif not firebase_admin._apps:
            print("[Firebase] No credentials file found. Using mock Firestore")
            db_firestore = None
        else:
            db_firestore = firestore.client()
            print("[Firebase] Using existing Firebase Admin SDK connection")
    except Exception as e:
        print(f"[Firebase] Error initializing Firestore: {e}")
        print("[Firebase] Using mock Firestore")
        db_firestore = None


async def persist_data(payload):
    """
    Persist sensor data to Firebase Realtime Database and Firestore.
    
    Args:
        payload: JSON string containing sensor data
    """
    global database, db_firestore
    
    # Initialize Firebase if not already done
    if database is None and db_firestore is None:
        initialize_firebase()
    
    try:
        # Parse the payload
        data = json.loads(payload) if isinstance(payload, str) else payload
        
        # Add timestamp
        data['timestamp'] = datetime.now().isoformat()
        
        print(f"[Persistence] Persisting data: {data}")
        
        # Persist to Realtime Database
        if database:
            try:
                result = database.child('temperature').push(data)
                print(f"[Persistence] Saved to Realtime DB: {result['name']}")
            except Exception as e:
                print(f"[Persistence] Error saving to Realtime DB: {e}")
        else:
            print(f"[Persistence] Mock Realtime DB: Would save {data}")
        
        # Persist to Firestore
        if db_firestore:
            try:
                doc_ref = db_firestore.collection('temperature').document()
                doc_ref.set(data)
                print(f"[Persistence] Saved to Firestore: {doc_ref.id}")
            except Exception as e:
                print(f"[Persistence] Error saving to Firestore: {e}")
        else:
            print(f"[Persistence] Mock Firestore: Would save {data}")
        
    except json.JSONDecodeError as e:
        print(f"[Persistence] Error parsing JSON: {e}")
    except Exception as e:
        print(f"[Persistence] Error persisting data: {e}")


def get_recent_readings(limit=10):
    """
    Retrieve recent temperature readings from Firestore.
    
    Args:
        limit: Maximum number of readings to retrieve
        
    Returns:
        List of temperature readings
    """
    global db_firestore
    
    if not db_firestore:
        initialize_firebase()
    
    try:
        if db_firestore:
            docs = db_firestore.collection('temperature')\
                .order_by('timestamp', direction=firestore.Query.DESCENDING)\
                .limit(limit)\
                .stream()
            
            readings = []
            for doc in docs:
                data = doc.to_dict()
                data['id'] = doc.id
                readings.append(data)
            
            return readings
        else:
            print("[Persistence] Mock Firestore: No data available")
            return []
    except Exception as e:
        print(f"[Persistence] Error retrieving data: {e}")
        return []
