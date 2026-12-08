return {
  "lervag/vimtex",
  lazy = false, -- The global inverse-search command must be available on startup.
  init = function()
    -- Keep Zathura sharp on fractionally scaled displays.
    vim.env.GDK_BACKEND = "x11"
    vim.env.GDK_SCALE = "1"
    vim.g.vimtex_view_method = "zathura_simple" -- Avoid depending on xdotool.
    vim.g.vimtex_complete_enabled = 0 -- Blink uses Texlab's LSP completion.
  end,
}
