package org.websparrow.dao;

import java.util.List;

import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.stereotype.Repository;

import org.websparrow.entity.Ticket;
import org.websparrow.enums.Priority;
import org.websparrow.enums.Status;
import org.websparrow.repository.TicketRepository;

@Repository
public class TicketDAO {

	@Autowired
	private TicketRepository ticketRepository;

	public List<Ticket> get() {
		return ticketRepository.findAll();
	}

	public Ticket save(Ticket ticket) {
		return ticketRepository.save(ticket);
	}

	public void delete(int id) {
		ticketRepository.deleteById(id);
	}

    public List<Ticket> findByStatus(Status status) {
        return ticketRepository.findByStatus(status);
    }

    public List<Ticket> findByPriority(Priority priority) {
        return ticketRepository.findByPriority(priority);
    }

    public List<Ticket> search(String keyword) {
        return ticketRepository.findByTitleContainingIgnoreCase(keyword);
    }

    public List<Ticket> searchTickets(Status status, Priority priority, String keyword) {
        return ticketRepository.searchTickets(status, priority, keyword);
    }
}
