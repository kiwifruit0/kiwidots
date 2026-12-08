return {
	{
		"nvim-telescope/telescope.nvim",
		branch = "master",
		dependencies = { "nvim-lua/plenary.nvim" },
		keys = {
			{ "<leader>ff", "<cmd>Telescope find_files<cr>", desc = "Telescope find files" },
			{ "<leader>fg", "<cmd>Telescope git_files<cr>", desc = "Telescope find git files" },
			{
				"<leader>fs",
				function()
					local actions = require("telescope.actions")
					require("telescope.builtin").live_grep({
						mappings = {
							i = { ["<CR>"] = actions.select_default + actions.center },
							n = { ["<CR>"] = actions.select_default + actions.center },
						},
					})
				end,
				desc = "Search within files",
			},
			{
				"<leader>fh",
				function()
					require("telescope.builtin").find_files({ hidden = true })
				end,
				desc = "Telescope find hidden files",
			},
			{ "<leader>ds", "<cmd>Telescope lsp_document_symbols<cr>", desc = "Find document symbols" },
			{ "<leader>ws", "<cmd>Telescope lsp_dynamic_workspace_symbols<cr>", desc = "Find workspace symbols" },
			{ "<leader>gr", "<cmd>Telescope lsp_references<cr>", desc = "Find references" },
		},
		opts = {
			extensions = {
				fzf = {
					fuzzy = true, -- false will only do exact matching
					override_generic_sorter = true, -- override the generic sorter
					override_file_sorter = true, -- override the file sorter
					case_mode = "smart_case", -- or "ignore_case" or "respect_case"
					-- the default case_mode is "smart_case"
				},
			},
		},
	},
	{
		"nvim-telescope/telescope-ui-select.nvim",
		config = function()
			require("telescope").setup({
				pickers = {
					colorscheme = {
						enable_preview = true,
					},
				},
				extensions = {
					["ui-select"] = {
						require("telescope.themes").get_dropdown({}),
					},
				},
			})
			require("telescope").load_extension("ui-select")
		end,
	},
	{
		"nvim-telescope/telescope-fzf-native.nvim",
		build = "cmake -S. -Bbuild -DCMAKE_BUILD_TYPE=Release && cmake --build build --config Release --target install",
	},
}
