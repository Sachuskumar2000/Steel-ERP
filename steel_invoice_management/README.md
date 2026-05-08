
        Frontend Workflow (User Flow)
			Open Odoo frontend and navigateInvoicing module.
			Create a new Invoice.
			In the invoice lines, select a Steel Product.
			Enter required details (Thickness, Width, Length, Grade, Quantity).
			System auto-calculates amount based on Rate per MT.
			Click Confirm.
			On confirmation:
			Stock is validated automatically
			Invoice is posted
			Stock is reduced from inventory
			If stock is not available:
			System shows warning/error
			Prevents confirmation or stops workflow
        
        
         
		##STEEL TRADING MODULE – PROJECT SUMMARY
		
		# Overview
		
		A simple Odoo-based module developed for managing steel trading operations, including product handling, invoicing, and stock management.
		
		
		# Data Structure (Steel Products)
		
		Each steel item is stored with key attributes:
		
		Product Type (Plate, Roll, etc.)
		Thickness
		Width
		Length
		Grade
		Quantity (Nos & MT)
		Rate per MT
		
		This structure ensures accurate tracking of both physical and pricing details.
		
		Invoice Lines
		Steel products are added as invoice lines dynamically.
		Each line calculates:
		Quantity in MT/Nos
		Rate per MT
		Subtotal amount
		Confirm Process
		
		On clicking Confirm:
		
		Invoice/Sale Order is validated
		Stock validation is triggered
		Stock moves are created automatically
		
		
		Stock Management
		Stock is reduced automatically after confirmation
		Inventory updates reflect real-time availability
		
		
		Stock Availability Check
		System checks stock before confirmation
		
		If stock is insufficient:
		Warning/Error is raised
		Confirmation is blocked (or handled based on configuration)
		
		
		Result
		Automated steel order processing
		Accurate invoicing
		Real-time stock control
		Prevention of over-selling