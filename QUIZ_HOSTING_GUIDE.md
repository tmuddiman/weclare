# Chapter 7 Quiz - Hosting and Response Collection Guide

## Overview
The Chapter 7 Quiz is a self-contained HTML file that includes student information collection, automatic grading, and multiple response collection methods.

---

## 🚀 Hosting Options

### Option 1: GitHub Pages (Recommended - FREE)

**Steps:**
1. Create a new repository on GitHub or use existing one
2. Upload `chapter7-quiz.html` to your repository
3. Go to repository Settings → Pages
4. Under "Source", select main branch
5. Click Save
6. Your quiz will be available at: `https://yourusername.github.io/repository-name/chapter7-quiz.html`

**Advantages:**
- Completely free
- Easy to update (just commit new changes)
- Reliable and fast
- No server management needed

---

### Option 2: Google Drive (Simple - FREE)

**Steps:**
1. Upload `chapter7-quiz.html` to Google Drive
2. Right-click the file → Share → Change to "Anyone with the link"
3. Copy the file ID from the share link
4. Share this URL with students: `https://drive.google.com/file/d/FILE_ID/view`

**Advantages:**
- Very simple
- No coding required
- Works immediately

**Disadvantages:**
- Students need to download and open locally
- No automatic response collection

---

### Option 3: Local/School Network

**Steps:**
1. Place `chapter7-quiz.html` in a shared network folder
2. Students open the file directly from the network location
3. Results are saved to their browser's localStorage

**Advantages:**
- No internet required
- Works on school network
- Complete privacy

**Disadvantages:**
- Students must be on the same network
- No centralized collection

---

### Option 4: Web Hosting Services

**Free Options:**
- **Netlify** (netlify.com)
  - Drag and drop the HTML file
  - Instant deployment
  - Free SSL certificate

- **Vercel** (vercel.com)
  - Similar to Netlify
  - Fast deployment

- **Neocities** (neocities.org)
  - Simple hosting for static sites
  - Easy to use

**Steps (General):**
1. Sign up for free account
2. Upload `chapter7-quiz.html`
3. Get your unique URL
4. Share with students

---

## 📊 Response Collection Methods

### Method 1: JSON File Downloads (Current Default)

**How it works:**
- When students click "Submit Quiz", a JSON file automatically downloads
- File contains: student name, class, all answers, scores, timestamp

**To collect responses:**
1. Have students email you their downloaded JSON files
2. Or students save to a shared folder/Google Drive
3. Files are named: `StudentName_Chapter7_Quiz.json`

**Advantages:**
- No server setup needed
- Works offline
- Complete data capture

**Disadvantages:**
- Manual collection required
- Students must remember to submit file

---

### Method 2: Google Forms Integration

**Setup:**
1. Create a Google Form with these fields:
   - Student Name (Short answer)
   - Class/Period (Short answer)
   - Quiz Data (Paragraph - for JSON)

2. Get the form's POST URL:
   - Open form in edit mode
   - Click the three dots → "Get pre-filled link"
   - Fill in dummy data
   - Copy the URL

3. In `chapter7-quiz.html`, find this line (around line 527):
   ```javascript
   const FORM_SUBMIT_URL = ''; // Add your Google Form or server endpoint URL here
   ```

4. Replace with your form URL:
   ```javascript
   const FORM_SUBMIT_URL = 'https://docs.google.com/forms/d/e/YOUR_FORM_ID/formResponse';
   ```

**Advantages:**
- Automatic collection
- Responses in Google Sheets
- Easy to analyze

---

### Method 3: Email Integration (Using Formspree)

**Setup:**
1. Sign up at formspree.io (free tier available)
2. Create a new form
3. Get your endpoint URL
4. Update `FORM_SUBMIT_URL` in the HTML file:
   ```javascript
   const FORM_SUBMIT_URL = 'https://formspree.io/f/YOUR_FORM_ID';
   ```

**Advantages:**
- Responses sent to your email
- No Google account needed
- Simple setup

---

### Method 4: Custom Server (Advanced)

**For schools with IT departments:**

Create a simple server endpoint that accepts POST requests:

```javascript
// Example Node.js/Express endpoint
app.post('/submit-quiz', (req, res) => {
  const results = req.body;
  // Save to database or file
  fs.appendFileSync('quiz-results.json', JSON.stringify(results) + '\n');
  res.json({ success: true });
});
```

Update `FORM_SUBMIT_URL` to point to your server.

---

## 📋 Data Structure

Each submission contains:

```json
{
  "student": {
    "name": "John Doe",
    "class": "Period 3"
  },
  "scores": [
    {
      "trial": "Vocabulary",
      "score": { "correct": 7, "total": 8 }
    }
  ],
  "totalScore": {
    "correct": 38,
    "total": 40
  },
  "answers": {
    "0-1": "A source of prophecy/wisdom",
    "0-2": "Half-human, half-god"
  },
  "submittedAt": "2025-12-01T10:30:00.000Z"
}
```

---

## 🔧 Customization Options

### Change Auto-Save Behavior

The quiz automatically saves to localStorage. To disable:

Find and remove this line in each `handleAnswer` function:
```javascript
saveToLocalStorage();
```

### Require All Answers Before Submission

Already implemented! The submit button is disabled until all questions are answered.

### Change Styling

Modify the `<style>` section at the top of the HTML file.

### Add More Questions

Edit the `trials` array in the JavaScript section.

---

## 📱 Testing Checklist

Before deploying to students:

- [ ] Test on Chrome
- [ ] Test on Firefox
- [ ] Test on Safari
- [ ] Test on mobile devices
- [ ] Verify submit functionality
- [ ] Check that downloads work
- [ ] Test form submission (if configured)
- [ ] Verify all questions display correctly
- [ ] Test student info entry
- [ ] Confirm localStorage saves work

---

## 🎓 Student Instructions Template

Share this with students:

```
CHAPTER 7 QUIZ INSTRUCTIONS

1. Go to: [YOUR_QUIZ_URL_HERE]

2. Enter your full name and class/period

3. Complete all 5 quiz sections:
   - Vocabulary
   - Character Quest
   - Fact or Myth
   - Comprehension
   - Camp Details

4. You'll see instant feedback on your answers

5. When finished, click "Submit Quiz"

6. A file will download - email this to [YOUR_EMAIL]
   OR upload to [SHARED_FOLDER_LINK]

7. Due date: [DATE]

Note: Your progress is automatically saved in your browser!
```

---

## 🔒 Privacy & Security

- All data is stored locally in student's browser
- No tracking or analytics by default
- Student information is only shared when they submit
- JSON files contain only quiz-related data
- No third-party cookies

---

## 💡 Tips for Success

1. **Test First**: Always test with a few students before rolling out to everyone

2. **Backup Plan**: Have a paper version ready just in case

3. **Clear Deadline**: Set a specific due date for submissions

4. **Support**: Provide help for students who have technical issues

5. **Collection**: Set up a specific folder or email for submissions

6. **Grading**: Import JSON files into a spreadsheet for easy grading

---

## 📞 Troubleshooting

### Quiz won't load
- Check browser (use Chrome, Firefox, or Safari)
- Disable browser extensions
- Try incognito/private mode

### Submit button is disabled
- Ensure all questions are answered
- Check each tab for unanswered questions

### Download doesn't work
- Check browser download settings
- Look in Downloads folder
- Try different browser

### Lost progress
- Check if localStorage was cleared
- Ensure using same browser/device
- Don't use incognito mode (progress won't save)

---

## 📊 Analyzing Results

### Manual Analysis
1. Collect all JSON files
2. Use online JSON viewer (jsonviewer.stack.hu)
3. Copy scores to spreadsheet

### Automated Analysis (Python)
```python
import json
import pandas as pd

# Load all JSON files
results = []
for file in json_files:
    with open(file) as f:
        results.append(json.load(f))

# Convert to DataFrame
df = pd.DataFrame(results)
df.to_excel('quiz_results.xlsx')
```

---

## 🆘 Need Help?

For technical support:
1. Check browser console for errors (F12 → Console)
2. Verify file path and URL are correct
3. Test on different device/browser
4. Contact your IT department for hosting help

---

## 📄 License

This quiz is free to use for educational purposes. Feel free to modify and adapt for your classroom needs.
