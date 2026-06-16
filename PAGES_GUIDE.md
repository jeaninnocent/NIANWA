# NianwaSafe Pages Guide

Complete overview of all pages in the NianwaSafe platform with descriptions, features, and responsive behavior.

---

## 1. LOGIN PAGE (`/login/`)

### Purpose
Main entry point for existing users to access their dashboard.

### Features
- Split layout on desktop (brand section + form)
- Email input with validation
- Password input with visibility toggle button
- "Remember me" checkbox (saves email to localStorage)
- Forgot password link
- Social login buttons (Google, GitHub)
- Responsive design (stacks on mobile)

### Responsive Behavior
- **Desktop (1024px+)**: 
  - Left side: Brand section with logo, headline, and features list
  - Right side: Login form
  - Side by side layout
  
- **Tablet (768-1023px)**:
  - Form and brand section reordered
  - Slightly smaller typography
  - Single login section
  
- **Mobile (480-767px)**:
  - Brand section below form
  - Centered layout
  - Touch-friendly buttons (48px minimum)
  - Full-width inputs
  
- **Small Mobile (<380px)**:
  - Compact padding
  - Reduced font sizes
  - Minimal brand display

### URL
```
http://localhost:8000/login/
```

---

## 2. REGISTER PAGE (`/register/`)

### Purpose
New user registration and account creation with validation.

### Features
- Form fields:
  - First name & Last name (side-by-side)
  - Email address
  - Medical specialty (dropdown)
  - License number
  - Password with strength indicator
  - Confirm password
  - Terms & conditions checkbox
- Real-time password strength visualization
- Social registration options
- Link to login page for existing users

### Password Strength Indicator
- **Weak** (0-33%): Red bar - Less than 8 characters or missing variety
- **Medium** (34-66%): Orange bar - 8+ characters with some complexity
- **Strong** (67-100%): Green bar - 8+ chars, uppercase, lowercase, numbers, special chars

### Responsive Behavior
- **Desktop (1024px+)**: 
  - Two-column form fields (first/last name, form rows)
  - Single column social buttons below
  
- **Tablet (768-1023px)**:
  - Reduced padding and gaps
  - Improved button sizes
  
- **Mobile (480-767px)**:
  - Single column layout
  - Full-width inputs and buttons
  - Stack all form rows
  
- **Small Mobile (<380px)**:
  - Minimal spacing
  - Compact form

### URL
```
http://localhost:8000/register/
```

---

## 3. FORGOT PASSWORD PAGE (`/forgot-password/`)

### Purpose
3-step wizard for password reset with email verification.

### Step 1: Email Submission
- User enters email address
- Button: "Envoyer le Code"

### Step 2: Code Verification
- 4-digit code input fields (auto-advance between fields)
- 60-second countdown timer for code resend
- Resend button appears after countdown
- Button: "Vérifier"

### Step 3: New Password
- Password field with strength indicator
- Confirm password field
- Security tips display
- Button: "Réinitialiser le MDP"

### Success Screen
- Checkmark icon
- Success message
- Link to login page

### Responsive Behavior
- **Desktop (1024px+)**:
  - Full step indicator display
  - Side-by-side buttons
  - Clear step progression
  
- **Tablet (768-1023px)**:
  - Adjusted step connector widths
  - Buttons remain side-by-side
  
- **Mobile (480-767px)**:
  - Step names smaller (11px)
  - Stacked buttons
  - Smaller code input fields
  - Reduced padding
  
- **Small Mobile (<380px)**:
  - Minimal step display
  - Compact input fields

### URL
```
http://localhost:8000/forgot-password/
```

---

## 4. DASHBOARD PAGE (`/`)

### Purpose
Main hub showing key health metrics and performance indicators.

### Features
- 4 KPI cards:
  - Patients actifs (Active patients)
  - Alertes ce mois (Alerts this month)
  - Prédictions possibles (Possible predictions)
  - Taux de récupération (Recovery rate)
- 2 Charts:
  - Doughnut chart (patient status distribution)
  - Line chart (weekly data trend)
- Quick navigation to other sections
- Sidebar with main menu

### Responsive Behavior
- **Desktop (1024px+)**: 
  - Full sidebar visible
  - 2x2 KPI grid
  - Both charts visible
  
- **Tablet (768-1023px)**:
  - Sidebar adjusts width
  - 2x2 KPI grid
  - Charts stack or resize
  
- **Mobile (480-767px)**:
  - Hamburger menu
  - Single column KPI cards
  - Charts stack vertically
  - Sidebar converts to horizontal nav
  
- **Small Mobile (<380px)**:
  - Compact KPI cards
  - Reduced chart sizes

### URL
```
http://localhost:8000/
```

---

## 5. ANALYSE PAGE (`/analyse/`)

### Purpose
Dedicated page for stroke prediction model analysis and risk assessment.

### Features
- Prediction form with multiple input fields
- Patient data input
- Risk factor checkboxes
- Model parameters
- Prediction result display
- Risk score visualization
- Historical predictions chart

### Form Sections
1. Patient Demographics
2. Vital Signs
3. Medical History
4. Lifestyle Factors
5. Risk Factors

### Responsive Behavior
- **Desktop**: Form side-by-side with results
- **Tablet**: Stacked layout with adjusted widths
- **Mobile**: Single column form
- **Small Mobile**: Compact form with minimal spacing

### URL
```
http://localhost:8000/analyse/
```

---

## 6. SENSORS PAGE (`/capteurs/`)

### Purpose
Real-time monitoring of T-shirt connected sensors and vital signs.

### Features
- 4 Sensor Cards (live data):
  1. **Fréquence Cardiaque** (Heart Rate)
     - BPM display
     - Status indicator
     - Normal/Warning/Critical states
  
  2. **Pression Artérielle** (Blood Pressure)
     - Systolic/Diastolic
     - Status indicator
     
  3. **SpO2** (Oxygen Saturation)
     - Percentage display
     - Status indicator
     
  4. **Température** (Temperature)
     - Celsius display
     - Status indicator

- 3D T-shirt Illustration
  - Shows sensor placement
  - Animated sensor dots
  - Pulse animation

- Data Charts
  - 24-hour heart rate chart
  - 24-hour SpO2 chart
  - Live updates every 3 seconds

- Historical Data Table
  - Timestamp, Heart Rate, BP, SpO2, Temperature
  - Sortable columns

- Device Status Panel
  - Battery level
  - Signal strength
  - Last sync time
  - Connection status

### Live Data Simulation
The page simulates real sensor data with:
- Random variations within normal ranges
- Updates every 3 seconds
- Realistic vital sign patterns

### Responsive Behavior
- **Desktop (1024px+)**:
  - 4 sensor cards in 2x2 grid
  - T-shirt illustration on right
  - Charts in full width below
  
- **Tablet (768-1023px)**:
  - 2x2 sensor grid
  - T-shirt resizes
  - Charts below
  
- **Mobile (480-767px)**:
  - Single column sensor cards
  - T-shirt stacks
  - Charts full width
  - Table scrollable
  
- **Small Mobile (<380px)**:
  - Compact card layouts
  - Reduced T-shirt size
  - Mini charts

### URL
```
http://localhost:8000/capteurs/
```

---

## 7. ALERTS PAGE (`/alertes/`)

### Purpose
Emergency alert management and emergency contact coordination.

### Features
- Statistics Dashboard (4 cards):
  - Active alerts count
  - Critical alerts
  - Warnings this month
  - Response time average

- Active Alerts List:
  - Severity levels (Critique, Attention, Info)
  - Timestamp
  - Patient name
  - Alert description
  - Action buttons (Details, Resolve)

- Emergency Contacts Section:
  - Pre-configured contacts (Family, Doctor)
  - Contact type (Phone number or email)
  - Quick action buttons:
    - **Call**: Initiates phone call
    - **SMS**: Sends text message
    - **Edit**: Modify contact info

- Add/Edit Contact Modal:
  - Contact name
  - Relationship type
  - Phone/Email
  - Priority level
  - Save/Cancel buttons

- Contact Management
  - Add new contacts
  - Edit existing contacts
  - Delete contacts
  - localStorage-based storage (demo)

### Alert Severity Levels
- 🔴 **Critique** (Red): Immediate medical attention required
- 🟠 **Attention** (Orange): Requires follow-up
- 🔵 **Info** (Blue): Informational alerts

### Responsive Behavior
- **Desktop (1024px+)**:
  - 4 stat cards in grid
  - Alerts list in full width
  - Contacts section below
  
- **Tablet (768-1023px)**:
  - 2x2 stat grid
  - Alerts list adjusted
  - Contacts responsive
  
- **Mobile (480-767px)**:
  - Single column stat cards
  - Full-width alerts
  - Stacked contacts
  - Modal-friendly buttons
  
- **Small Mobile (<380px)**:
  - Compact stat display
  - Reduced alert detail

### URL
```
http://localhost:8000/alertes/
```

---

## 8. PATIENTS PAGE (`/patients/`)

### Purpose
Patient management system with registration and record keeping.

### Features
- Add New Patient Form:
  - Full name
  - Age
  - Medical record number
  - Contact information
  - Auto-generated Patient ID (NS-AAAA-NNNNNNNNNN)
  
- Patient Data Table:
  - Patient ID (auto-generated, read-only)
  - Name
  - Age
  - Registration date
  - Status (Active/Inactive)
  - Action buttons (View, Edit, Delete)

- Patient ID Format
  - `NS-AAAA-NNNNNNNNNN`
  - NS = "Nianwa Safe"
  - AAAA = Current inscription year (e.g., 2024, 2025)
  - NNNNNNNNNN = 10-digit auto-incrementing counter
  - Example: `NS-2025-0000000001`

- ID Generation Logic:
  - Automatically counts existing patients for the current year
  - Increments counter for each new patient
  - Preserves existing IDs during edits
  - localStorage-based storage (demo)

- Edit Patient Modal:
  - Modify patient details
  - Patient ID remains fixed
  - Save changes
  - Cancel button

### Responsive Behavior
- **Desktop (1024px+)**:
  - Form and table side-by-side or full width
  - Table with full details
  - Multiple columns visible
  
- **Tablet (768-1023px)**:
  - Form takes full width
  - Table below with adjusted columns
  
- **Mobile (480-767px)**:
  - Form stacks
  - Table scrollable horizontally
  - Reduced columns (ID, Name, Actions)
  - Buttons in rows
  
- **Small Mobile (<380px)**:
  - Compact form inputs
  - Minimal table columns

### URL
```
http://localhost:8000/patients/
```

---

## 9. PARAMETERS PAGE (`/parametres/`)

### Purpose
System configuration and user preferences management.

### Features
- Profile Settings:
  - Display name
  - Email address
  - Specialty
  - License number
  - Profile picture

- Notification Settings:
  - Email alerts
  - SMS alerts
  - In-app notifications
  - Alert frequency

- System Settings:
  - Data refresh rate
  - Chart update interval
  - Theme (Light/Dark)
  - Language (FR/EN)

- Privacy & Security:
  - Change password
  - Two-factor authentication
  - Session management
  - Data export

- Advanced Options:
  - API key management
  - Third-party integrations
  - Backup & restore
  - System logs

### Responsive Behavior
- **Desktop (1024px+)**:
  - Left sidebar with sections
  - Right panel with content
  - Full form displays

- **Tablet (768-1023px)**:
  - Sidebar and content both visible
  - Adjusted spacing

- **Mobile (480-767px)**:
  - Tabbed or accordion interface
  - Single column layout
  - Full-width inputs

- **Small Mobile (<380px)**:
  - Compact tabs/accordion
  - Minimal padding

### URL
```
http://localhost:8000/parametres/
```

---

## Navigation Structure

### Main Menu (All Pages)
Available in sidebar or top navigation:
- 🏠 Dashboard
- 📊 Analyse
- 📱 Moniteurs (Sensors/Capteurs)
- 👥 Patients
- 🚨 Alertes
- ⚙️ Paramètres (Settings)

### Authentication Links
- Login: `/login/`
- Register: `/register/`
- Forgot Password: `/forgot-password/`

---

## Responsive Design Summary

### Breakpoints
| Device Type | Screen Size | Layout |
|---|---|---|
| Desktop | 1024px+ | Full layout, 2+ columns |
| Tablet | 768-1023px | Adjusted spacing, responsive grids |
| Mobile | 480-767px | Single column, stacked layout |
| Small Mobile | <380px | Compact layout, minimal spacing |

### Touch Optimization
- Minimum button size: 44x44px (mobile)
- Touch-friendly spacing: 12px+ gap
- Readable font sizes: 16px+ for inputs on mobile
- Adequate padding: 12px+ on mobile

### Performance
- Responsive CSS with media queries
- No heavy JavaScript (basic validation only)
- localStorage for demo data
- Lightweight icons (Font Awesome CDN)

---

## Color Scheme Reference

All pages use the unified color palette:

```
Primary Gradient:    #667eea (Purple) → #764ba2 (Magenta)
Success:            #4cc9f0 (Cyan)
Danger:             #f72585 (Red)
Warning:            #f8961e (Orange)
Dark:               #1a1a2e
Light:              #f0f2f5
Gray:               #6c757d
```

---

## Accessibility Notes

### Current Features
- Color contrast ratios meet WCAG AA standards
- Form labels associated with inputs
- Focus states clearly visible
- Semantic HTML structure
- Icon labels for icon-only buttons

### Recommended Improvements
- Add ARIA labels for screen readers
- Add skip-to-content links
- Keyboard navigation support
- Focus management in modals
- Error message associations

---

## Testing Checklist

- [ ] All pages load without console errors
- [ ] Navigation works between all pages
- [ ] Forms validate input correctly
- [ ] Responsive layout on mobile (480px)
- [ ] Responsive layout on tablet (768px)
- [ ] Responsive layout on desktop (1024px+)
- [ ] Touch targets are adequate (44px+)
- [ ] Colors are readable on all devices
- [ ] localStorage functions work
- [ ] Modal dialogs open/close correctly
- [ ] Charts display data correctly
- [ ] Tables are sortable
- [ ] Buttons have hover/active states

---

*Complete page documentation for NianwaSafe Platform*
