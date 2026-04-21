import logging
import os 
import asyncio
import io
import openpyxl
import datetime
from flask import Flask
from threading import Thread
from aiogram import Bot, Dispatcher, executor, types
from aiogram.contrib.fsm_storage.memory import MemoryStorage
from aiogram.dispatcher import FSMContext
from aiogram.dispatcher.filters.state import State, StatesGroup
from supabase import create_client, Client

# আপনার ডাটাবেস তথ্য
SUPABASE_URL = "https://wvczkeugwcfhyizibafs.supabase.co"
SUPABASE_KEY = "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJpc3MiOiJzdXBhYmFzZSIsInJlZiI6Ind2Y3prZXVnd2NmaHlpemliYWZzIiwicm9sZSI6InNlcnZpY2Vfcm9sZSIsImlhdCI6MTc3NjE2NzQ1NywiZXhwIjoyMDkxNzQzNDU3fQ.xERE9HIq7fttGUaow9VwKn_A1YaoRr-w7OMf4eFJm3I"
supabase: Client = create_client(SUPABASE_URL, SUPABASE_KEY)
FILE_STORAGE_CHANNEL = -1003992295257  # এখানে আপনার প্রাইভেট চ্যানেলের আসল আইডি দিন

# পুরোনো ইউজারদের মনে রাখার ক্যাশে এবং নতুনদের লাইনে দাঁড় করানোর কিউ
known_users_cache = set()
start_queue = asyncio.Queue()
ig_file_queue = asyncio.Queue()
fb_file_queue = asyncio.Queue()
async def process_start_queue():
    while True:
        try:
            # লাইন (Queue) থেকে একজন ইউজারের ডাটা নিচ্ছি
            data = 
