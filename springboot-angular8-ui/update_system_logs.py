
import os

html_content = """<div class="space-y-6">
    <!-- Header -->
    <div class="flex justify-between items-center gap-4">
        <div>
            <h1 class="text-2xl font-bold text-dark dark:text-light">System Logs</h1>
            <p class="text-sm text-grey">View system activities and errors</p>
        </div>
    </div>

    <!-- Logs Console -->
    <div class="card bg-[#1e1e1e] border-secondary/20">
        <div class="p-4 font-mono text-xs h-[500px] overflow-y-auto custom-scrollbar">
            <div *ngFor="let log of logs" class="mb-1 hover:bg-white/5 p-0.5 rounded">
                <span class="text-grey mr-2">[{{log.timestamp | date:'medium'}}]</span>
                <span [ngClass]="{
                    'text-blue-400': log.level === 'INFO',
                    'text-yellow-400': log.level === 'WARN',
                    'text-red-400': log.level === 'ERROR'
                }" class="font-bold mr-2">{{log.level}}</span>
                <span class="text-gray-300">{{log.message}}</span>
            </div>
            <div *ngIf="logs.length === 0" class="text-grey text-center py-10">
                No logs available.
            </div>
        </div>
    </div>
</div>
"""

file_path = r"c:\xampp\htdocs\demo\springboot-angular8-ui\src\app\system-logs\system-logs.component.html"
with open(file_path, "w", encoding="utf-8") as f:
    f.write(html_content)

print(f"Successfully updated {file_path}")
