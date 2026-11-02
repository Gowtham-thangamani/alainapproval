"""Admin sign-in screen — reference 22. The existing client-side login script is preserved verbatim except
for the password-visibility toggle, which now swaps sprite icons instead of Font Awesome classes."""
from ..components import Page, brand, eyebrow, headline, icon, photo

TITLE = "Admin Sign In | Al Ain Approval"
DESCRIPTION = "Administrator sign-in for the Al Ain Approval website."

LEGACY_SCRIPT = r"""
function togglePassword() {
    const password = document.getElementById('password');
    const icon = document.getElementById('passwordIcon');
    const use = icon.querySelector('use');
    const base = use.getAttribute('href').split('#')[0];
    if (password.type === 'password') {
        password.type = 'text';
        use.setAttribute('href', base + '#eye-off');
    } else {
        password.type = 'password';
        use.setAttribute('href', base + '#eye');
    }
}

// Log login activity with timestamp
function logLoginActivity(email, action, success) {
    const loginHistory = JSON.parse(localStorage.getItem('loginHistory') || '[]');
    loginHistory.unshift({
        user: email,
        action: action,
        success: success,
        timestamp: new Date().toISOString(),
        ip: '192.168.1.' + Math.floor(Math.random() * 255), // Simulated IP
        userAgent: navigator.userAgent.substring(0, 50)
    });
    if (loginHistory.length > 50) loginHistory.pop();
    localStorage.setItem('loginHistory', JSON.stringify(loginHistory));
}

// Log general activity
function logActivity(action, user) {
    const activities = JSON.parse(localStorage.getItem('activityLog') || '[]');
    activities.unshift({
        action: action,
        user: user,
        timestamp: new Date().toISOString()
    });
    if (activities.length > 100) activities.pop();
    localStorage.setItem('activityLog', JSON.stringify(activities));
}

document.getElementById('loginForm').addEventListener('submit', function(e) {
    e.preventDefault();

    const email = document.getElementById('email').value;
    const password = document.getElementById('password').value;

    // Demo credentials check (in production, this would be server-side)
    if (email === 'admin@alainapproval.com' && password === 'Admin@123') {
        document.getElementById('successAlert').textContent = 'Login successful! Redirecting...';
        document.getElementById('successAlert').style.display = 'block';
        document.getElementById('errorAlert').style.display = 'none';

        // Store session (demo)
        sessionStorage.setItem('adminLoggedIn', 'true');
        sessionStorage.setItem('adminEmail', email);
        sessionStorage.setItem('loginTime', new Date().toISOString());

        // Log successful login
        logLoginActivity(email, 'login', true);
        logActivity('Logged in successfully', email);

        setTimeout(() => {
            window.location.href = 'dashboard.html';
        }, 1000);
    } else {
        document.getElementById('errorAlert').textContent = 'Invalid email or password. Please try again.';
        document.getElementById('errorAlert').style.display = 'block';
        document.getElementById('successAlert').style.display = 'none';

        // Log failed login attempt
        logLoginActivity(email, 'login', false);
        logActivity('Failed login attempt', email);
    }
});

// Check if already logged in
if (sessionStorage.getItem('adminLoggedIn')) {
    window.location.href = 'dashboard.html';
}
"""


def build():
    p = Page(path="admin/index.html", title=TITLE, description=DESCRIPTION, root="../", noindex=True,
             og_image="al-ain-architecture", body_class="page-admin",
             extra_body=f"<script>{LEGACY_SCRIPT}</script>")
    card = (
        f'<div class="admin-card">{brand(p, size=56)}'
        '<div class="alert alert-success" id="successAlert" role="status" style="display:none"></div>'
        '<div class="alert alert-error" id="errorAlert" role="alert" style="display:none"></div>'
        '<form id="loginForm" class="form" autocomplete="on">'
        '<div class="form-grid">'
        f'<div class="field"><label for="email">Email address</label><div class="input-icon">{icon(p, "mail", 18)}'
        '<input id="email" type="email" name="email" placeholder="name@company.com" required autocomplete="username"></div></div>'
        f'<div class="field"><label for="password">Password</label><div class="input-icon">{icon(p, "lock", 18)}'
        '<input id="password" type="password" name="password" placeholder="Enter your password" required autocomplete="current-password">'
        f'<button class="toggle-pw" type="button" onclick="togglePassword()" aria-label="Show or hide password">'
        f'<svg class="icon" id="passwordIcon" width="18" height="18" aria-hidden="true" focusable="false"><use href="{p.root}images/icons/sprite.svg#eye"/></svg></button></div></div>'
        '</div>'
        '<div class="field-row"><label><input type="checkbox" name="remember"> Remember me</label>'
        '<a href="mailto:info@alainapproval.com?subject=Admin%20password%20reset">Forgot password?</a></div>'
        f'<button class="btn btn-primary" type="submit"><span>Sign in</span>{icon(p, "arrow-right", 18)}</button>'
        '</form><hr>'
        f'<a class="back-link" href="{p.root}index.html">{icon(p, "arrow-right", 18, "icon-flip")}Back to website</a></div>')
    body = (
        f'<div class="admin-split"><div class="admin-pane">{eyebrow("Admin sign-in")}'
        f'{headline("Administrator<br>sign in", tag="h1")}'
        '<p class="lead">Access the administrative area to manage content and settings.</p>'
        f'{card}</div>'
        f'<div class="admin-media">{photo(p, "al-ain-architecture", "", sizes="50vw", eager=True)}</div></div>')
    return [(p, body)]
