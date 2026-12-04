from talon import Module, actions, registry, settings

from ..gui.gui import open_gui, compute_table_height, PageScroller, Table

import egui

page_scrollers = {}
for scroller_name in ("arrow", "modifier", "number", "special", "function", "letter", "symbol"):
	page_scrollers[scroller_name] = PageScroller()

async def draw_list(ui, ui_wrapper, name, scroller_name, title):
	selected_list = name
	page_scroller = page_scrollers[scroller_name]

	# clicking the close button forces a refresh even though we are closing this gui.
	# #If we are closing this list, just return
	if not selected_list:
		return

	# Extract description from list declaration, i.e. mod.list(..., desc=...))
	if (desc := registry.decls.lists[selected_list].desc) is not None:
		subtitle = desc
	else:
		subtitle = ""

	ui_wrapper.header(title)
	if subtitle:
		ui.strong(subtitle)
	ui_wrapper.spacing()


	# setup paging handling
	page_size = settings.get("user.help_max_command_lines_per_page")
	page_scroller.page_size = page_size
	row_size = ui_wrapper.get_label_row_size()
	maximum_height = compute_table_height(
		row_size, ui_wrapper.get_item_spacing(), page_size
	)

	# get the list
	talon_list = actions.user.talon_get_active_registry_list(selected_list)
	table = Table(["Spoken Form", "Key"], 40)
	table.add_text_rows(list(talon_list.items()))


	# show the rows in a table
	if table.has_rows():
		await ui_wrapper.render_table(
			table,
			maximum_height=maximum_height,
			row_height=row_size,
			id_salt=title,
			scroller=page_scroller,
		)

	ui_wrapper.spacing()

	# show navigation buttons. these are arranged horizontally but will wrap onto more rows if needed
	async with ui.horizontal_wrapped():
		if len(table) > page_size:
			if ui_wrapper.button(f"{scroller_name} next"):
				page_scroller.page_down()

			if ui_wrapper.button(f"{scroller_name} previous"):
				page_scroller.page_up()
	
	

@open_gui(y=0, width=0.4, height=0.9, refresh_period="500ms")
async def gui(ui, ui_wrapper):
	async with ui.with_layout(egui.Layout.top_down(egui.Align.Center)):
		ui_wrapper.title("How to Press Keys")
		ui.strong("Command Mode")
		ui.add_space(5)
		ui.label("You press ordinary keys just by saying the spoken forms for the keys. You can do a keystroke by saying the name of a modifier key or multiple modifier keys followed by a key that is not a modifier. Keys in the lists denoted with a * and the modifier keys can only be used as part of a keystroke including a modifier or by saying \"press\" and then the name of the key.")

		ui.strong("Dictation Mode")
		ui.add_space(5)
		ui.label("In dictation mode, you press keys by saying press and then either a key to press or a keystroke.")
		ui.separator()
		# ui.add_space(10)
		# self.draw_menu_button(ui)
		# self.draw_close_menu_button(ui)
		async with ui.with_layout(egui.Layout.left_to_right(egui.Align.TOP)):
			async with ui.vertical() as vertical_ui:
				await draw_list(vertical_ui, ui_wrapper, "user.modifier_key", "modifier", "Modifier Keys")
				ui.add_space(5)
				await draw_list(vertical_ui, ui_wrapper, "user.arrow_key", "arrow", "Arrow Keys*")
				ui.add_space(5)
				await draw_list(vertical_ui, ui_wrapper, "user.number_key", "number", "Number Keys*")
			ui.separator()
			async with ui.vertical() as vertical_ui:
				await draw_list(vertical_ui, ui_wrapper, "user.special_key", "special", "Special Keys")
				await draw_list(vertical_ui, ui_wrapper, "user.function_key", "function", "Function Keys")
			ui.separator()
			async with ui.vertical() as vertical_ui:
				await draw_list(vertical_ui, ui_wrapper, "user.letter", "letter", "Letter Keys")
			ui.separator()
			async with ui.vertical() as vertical_ui:
				await draw_list(vertical_ui, ui_wrapper, "user.symbol_key", "symbol", "Symbol Keys")
		if ui_wrapper.command_button("help close"):
			gui.hide()

mod = Module()
@mod.action_class
class Actions:
	def help_keys():
		""""""
		gui.show()