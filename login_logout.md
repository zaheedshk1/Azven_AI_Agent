Your Gemini CLI is currently authenticated and has hit the quota limit for `gemini-3-flash-preview`.

To logout and login again with another Google account, follow these exact Windows PowerShell steps.

# 1️⃣ Stop Current Gemini Session

Inside terminal:

```powershell
Ctrl + C
```

if stuck, close terminal tab and reopen a new terminal.

---

# 2️⃣ Remove Current Gemini Authentication

In PowerShell run:

```powershell
Remove-Item -Recurse -Force "$env:USERPROFILE\.gemini"
```

This deletes the stored Gemini login session.

If PowerShell blocks it, use:

```powershell
cmd /c rmdir /s /q "%USERPROFILE%\.gemini"
```

---

# 3️⃣ Verify Logout

Run:

```powershell
gemini auth status
```

Expected result:

* not authenticated
  OR
* login required

---

# 4️⃣ Login Again With New Google Account

Run:

```powershell
gemini auth login
```

Browser will open.

Then:

* select new Gmail account
* approve permissions
* return to VSCode

---

# 5️⃣ Verify Active Account

Run:

```powershell
gemini auth status
```

Check:

* logged-in email
* active model access

---

# 6️⃣ Optional — Switch Model If Limits Continue

Your screenshot shows:

```text
gemini-3-flash-preview
```

You can switch to another available model:

```powershell
gemini --model gemini-2.5-pro
```

or

```powershell
gemini --model gemini-2.5-flash
```

You can also make it default:

```powershell
gemini config set model gemini-2.5-flash
```

---

# 7️⃣ Resume Your Current Task

After login:

```powershell
python -m pytest tests/unit/test_phase18_3.py
```

Your current failure is:

```text
AttributeError: 'dict' object has no attribute 'type'
```

That means:

* one resolver is returning a plain dictionary
* but the test expects an object/model with `.type`

So Gemini will likely need to:

* normalize return objects
  OR
* convert dict → Pydantic model

before Phase 18.3 can pass fully.
