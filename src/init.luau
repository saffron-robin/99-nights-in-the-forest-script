-- 99 Nights in the Forest Script (v3.6.7) — Main Loader Module
local HttpService = game:GetService("HttpService")
local Players = game:GetService("Players")

local Module = {
    Name = "99 Nights in the Forest Script",
    Version = "v3.6.7",
    Author = "Community Release",
}

function Module.Init(customConfig)
    local lp = Players.LocalPlayer
    if not lp then return false end
    return true
end

return Module
