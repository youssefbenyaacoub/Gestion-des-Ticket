
import os

html_content = """<div class="space-y-6">
    <!-- Header -->
    <div class="flex flex-col md:flex-row justify-between items-start md:items-center gap-4">
        <div>
            <h1 class="text-2xl font-bold text-dark dark:text-light">Settings</h1>
            <p class="text-sm text-grey">Manage your account settings and preferences</p>
        </div>
    </div>

    <div class="grid grid-cols-1 lg:grid-cols-2 gap-6">
        <!-- Profile Settings -->
        <div class="card h-full">
            <div class="p-4 border-b border-secondary/20 flex items-center gap-2">
                <i class="bi bi-person text-primary text-lg"></i>
                <h2 class="font-bold text-dark dark:text-light">Profile Information</h2>
            </div>
            <div class="p-6">
                <form (ngSubmit)="updateProfile()">
                    <div class="mb-4">
                        <label class="block text-xs font-bold text-grey uppercase mb-1">Username</label>
                        <input type="text" class="input-field" [(ngModel)]="currentUser.username" name="username">
                    </div>
                    <div class="mb-4">
                        <label class="block text-xs font-bold text-grey uppercase mb-1">Email Address</label>
                        <input type="email" class="input-field" [(ngModel)]="currentUser.email" name="email">
                    </div>
                    <div class="mb-6">
                        <label class="block text-xs font-bold text-grey uppercase mb-1">Role</label>
                        <input type="text" class="input-field bg-secondary/10 text-grey cursor-not-allowed" [value]="currentUser.role" disabled>
                        <p class="text-xs text-grey mt-1">Role cannot be changed.</p>
                    </div>
                    <div class="flex justify-end">
                        <button type="submit" class="btn btn-primary">Save Changes</button>
                    </div>
                </form>
            </div>
        </div>

        <!-- Security Settings -->
        <div class="card h-full">
            <div class="p-4 border-b border-secondary/20 flex items-center gap-2">
                <i class="bi bi-shield-lock text-primary text-lg"></i>
                <h2 class="font-bold text-dark dark:text-light">Security</h2>
            </div>
            <div class="p-6">
                <form (ngSubmit)="changePassword()">
                    <div class="mb-4">
                        <label class="block text-xs font-bold text-grey uppercase mb-1">Current Password</label>
                        <input type="password" class="input-field" [(ngModel)]="passwordObj.current" name="currentPassword">
                    </div>
                    <div class="mb-4">
                        <label class="block text-xs font-bold text-grey uppercase mb-1">New Password</label>
                        <input type="password" class="input-field" [(ngModel)]="passwordObj.new" name="newPassword">
                    </div>
                    <div class="mb-6">
                        <label class="block text-xs font-bold text-grey uppercase mb-1">Confirm New Password</label>
                        <input type="password" class="input-field" [(ngModel)]="passwordObj.confirm" name="confirmPassword">
                    </div>
                    <div class="flex justify-end">
                        <button type="submit" class="btn btn-primary bg-yellow-500 hover:bg-yellow-600 border-yellow-500 text-white">Change Password</button>
                    </div>
                </form>
            </div>
        </div>

        <!-- Preferences -->
        <div class="col-span-1 lg:col-span-2">
            <div class="card">
                <div class="p-4 border-b border-secondary/20 flex items-center gap-2">
                    <i class="bi bi-sliders text-primary text-lg"></i>
                    <h2 class="font-bold text-dark dark:text-light">Preferences</h2>
                </div>
                <div class="p-6">
                    <div class="flex justify-between items-center">
                        <div>
                            <h6 class="font-bold text-dark dark:text-light mb-1">Dark Mode</h6>
                            <p class="text-sm text-grey">Switch between light and dark themes</p>
                        </div>
                        <label class="relative inline-flex items-center cursor-pointer">
                            <input type="checkbox" class="sr-only peer" [checked]="isDarkTheme" (change)="toggleTheme()">
                            <div class="w-11 h-6 bg-secondary/30 peer-focus:outline-none peer-focus:ring-4 peer-focus:ring-primary/20 rounded-full peer peer-checked:after:translate-x-full peer-checked:after:border-white after:content-[''] after:absolute after:top-[2px] after:left-[2px] after:bg-white after:border-gray-300 after:border after:rounded-full after:h-5 after:w-5 after:transition-all peer-checked:bg-primary"></div>
                        </label>
                    </div>
                </div>
            </div>
        </div>
    </div>
</div>
"""

file_path = r"c:\xampp\htdocs\demo\springboot-angular8-ui\src\app\settings\settings.component.html"
with open(file_path, "w", encoding="utf-8") as f:
    f.write(html_content)

print(f"Successfully updated {file_path}")
