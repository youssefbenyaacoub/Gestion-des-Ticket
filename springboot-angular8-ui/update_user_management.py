
import os

html_content = """<div class="space-y-6">
    <!-- Header -->
    <div class="flex flex-col md:flex-row justify-between items-start md:items-center gap-4">
        <div>
            <h1 class="text-2xl font-bold text-dark dark:text-light">User Management</h1>
            <p class="text-sm text-grey">Manage system users and support agents</p>
        </div>
        <button class="btn btn-primary" (click)="resetForm()" data-bs-toggle="modal" data-bs-target="#userModal">
            <i class="bi bi-plus-lg me-2"></i> Add User
        </button>
    </div>

    <!-- User List -->
    <div class="card">
        <div class="table-container border-0 rounded-none">
            <table class="data-table">
                <thead>
                    <tr>
                        <th style="width: 80px;">ID</th>
                        <th>Name</th>
                        <th>Email</th>
                        <th>Role</th>
                        <th class="text-right">Actions</th>
                    </tr>
                </thead>
                <tbody>
                    <tr *ngFor="let user of users">
                        <td class="font-mono text-xs text-grey">#{{user.id}}</td>
                        <td>
                            <div class="flex items-center gap-3">
                                <div class="w-8 h-8 rounded-full bg-secondary/30 flex items-center justify-center text-sm font-bold text-dark">
                                    {{user.username.charAt(0).toUpperCase()}}
                                </div>
                                <div class="font-medium text-dark dark:text-light">{{user.username}}</div>
                            </div>
                        </td>
                        <td class="text-grey">{{user.email}}</td>
                        <td>
                            <span class="badge" [ngClass]="{
                                'badge-urgent': user.role === 'ADMIN',
                                'badge-medium': user.role === 'SUPPORT',
                                'badge-low': user.role === 'DEV'
                            }">{{user.role}}</span>
                        </td>
                        <td class="text-right">
                            <div class="flex justify-end gap-2">
                                <button class="btn btn-ghost p-1.5 rounded" (click)="editUser(user)" data-bs-toggle="modal" data-bs-target="#userModal">
                                    <i class="bi bi-pencil"></i>
                                </button>
                                <button class="btn btn-ghost p-1.5 rounded text-red-500 hover:bg-red-50 dark:hover:bg-red-900/20" (click)="deleteUser(user)">
                                    <i class="bi bi-trash"></i>
                                </button>
                            </div>
                        </td>
                    </tr>
                    <tr *ngIf="users.length === 0">
                        <td colspan="5" class="text-center py-12">
                            <div class="flex flex-col items-center justify-center text-grey">
                                <i class="bi bi-people text-4xl mb-2 opacity-50"></i>
                                <p>No users found.</p>
                            </div>
                        </td>
                    </tr>
                </tbody>
            </table>
        </div>
    </div>
</div>

<!-- Modal -->
<div class="modal fade" id="userModal" tabindex="-1" aria-hidden="true">
    <div class="modal-dialog">
        <div class="modal-content bg-white dark:bg-dark border border-secondary/20 shadow-xl rounded-lg">
            <div class="modal-header border-b border-secondary/20 p-4">
                <h5 class="modal-title text-lg font-bold text-dark dark:text-light">{{isUpdate ? 'Edit User' : 'Add User'}}</h5>
                <button type="button" class="btn-close dark:invert" data-bs-dismiss="modal"></button>
            </div>
            <div class="modal-body p-6">
                <form>
                    <div class="mb-4">
                        <label class="block text-xs font-bold text-grey uppercase mb-1">Name</label>
                        <input type="text" class="input-field" [(ngModel)]="userObj.username" name="username">
                    </div>
                    <div class="mb-4">
                        <label class="block text-xs font-bold text-grey uppercase mb-1">Email</label>
                        <input type="email" class="input-field" [(ngModel)]="userObj.email" name="email">
                    </div>
                    <div class="mb-4">
                        <label class="block text-xs font-bold text-grey uppercase mb-1">Role</label>
                        <select class="input-field" [(ngModel)]="userObj.role" name="role">
                            <option value="ADMIN">Admin</option>
                            <option value="SUPPORT">Support</option>
                            <option value="DEV">Developer</option>
                        </select>
                    </div>
                    <div class="mb-4">
                        <label class="block text-xs font-bold text-grey uppercase mb-1">Password</label>
                        <input type="password" class="input-field" [(ngModel)]="userObj.password" name="password">
                    </div>
                </form>
            </div>
            <div class="modal-footer border-t border-secondary/20 p-4 bg-light/50 dark:bg-dark/50">
                <button type="button" class="btn btn-ghost text-grey hover:text-dark dark:hover:text-light" data-bs-dismiss="modal">Cancel</button>
                <button type="button" class="btn btn-primary" (click)="saveUser()" data-bs-dismiss="modal">{{isUpdate ? 'Update' : 'Create'}}</button>
            </div>
        </div>
    </div>
</div>
"""

file_path = r"c:\xampp\htdocs\demo\springboot-angular8-ui\src\app\user-management\user-management.component.html"
with open(file_path, "w", encoding="utf-8") as f:
    f.write(html_content)

print(f"Successfully updated {file_path}")
