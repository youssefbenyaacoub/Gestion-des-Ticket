export interface Ticket {
    id: number;
    title: string;
    description: string;
    priority: 'URGENT' | 'HIGH' | 'MEDIUM' | 'LOW';
    status: 'NEW' | 'IN_PROGRESS' | 'RESOLVED' | 'CLOSED';
    assignedTo: string;
    createdDate: Date;
}
