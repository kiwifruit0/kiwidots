vim.filetype.add({
    extension = {
        ejs = "ejs",
        vil = "vil",
    },
})

vim.treesitter.language.register("json", "vil")

