package org.websparrow.service;

import java.util.List;

import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.stereotype.Service;

import org.websparrow.dao.TicketDAO;
import org.websparrow.entity.Ticket;
import org.websparrow.enums.Priority;
import org.websparrow.enums.Status;

@Service
public class TicketService {

	@Autowired
	private TicketDAO ticketDAO;

	public List<Ticket> get() {
		return ticketDAO.get();
	}

	public Ticket save(Ticket ticket) {
        if (ticket.getStatus() == null) {
            ticket.setStatus(Status.NEW);
        }
		return ticketDAO.save(ticket);
	}

	public void delete(int id) {
		ticketDAO.delete(id);
	}

    public List<Ticket> findByStatus(Status status) {
        return ticketDAO.findByStatus(status);
    }

    public List<Ticket> findByPriority(Priority priority) {
        return ticketDAO.findByPriority(priority);
    }

    public List<Ticket> search(String keyword) {
        return ticketDAO.search(keyword);
    }

    public List<Ticket> searchTickets(Status status, Priority priority, String keyword) {
        return ticketDAO.searchTickets(status, priority, keyword);
    }
}
