--!strict
-- Fish a Brainrot shop houses (2026-10-10): plank-sided market houses with shingled roofs, framed service window,
-- toothed awning, wall lanterns and a carved wooden name board. Edit-time builder; gameplay parts (deck, CounterAnchor,
-- counter, posts, ShopFascia lettering) are kept and only re-skinned.
-- Final source as run in Studio (ServerStorage.FishABrainrot.ReferenceStyleKit_20261010.ShopHouseBuilder).
-- Usage: require(builder).Build(workspace.FishABrainrotWorld, require(ReferenceStyleKit), "RodWorkshop")
local Builder = {}
-- iff() replaces Luau if-expressions so the Graphify parser can index this file (same values; arguments are simple)
local function iff(c: boolean, a: any, b: any): any
	if c then return a end
	return b
end

local DARK, WOOD, WOODL = Color3.fromRGB(88, 50, 26), Color3.fromRGB(140, 78, 36), Color3.fromRGB(170, 104, 52)
local STONE = Color3.fromRGB(176, 160, 140)
Builder.Config = {
	RodWorkshop = { siding = { Color3.fromRGB(184, 54, 42), Color3.fromRGB(162, 44, 34) }, roof = { Color3.fromRGB(74, 46, 30), Color3.fromRGB(60, 38, 26) }, ridge = "X", rise = 5.5, icon = "bobber", extra = "buoy", awning = Color3.new(0.152941, 0.537255, 0.862745) },
	BaitKitchen = { siding = { Color3.fromRGB(92, 200, 154), Color3.fromRGB(74, 178, 136) }, roof = { Color3.fromRGB(66, 44, 30), Color3.fromRGB(54, 36, 24) }, ridge = "Z", rise = 6, icon = "hook", extra = "barrels" },
	AquariumUpgrades = { siding = { Color3.fromRGB(216, 172, 112), Color3.fromRGB(196, 152, 94) }, roof = { Color3.fromRGB(96, 58, 34), Color3.fromRGB(80, 48, 28) }, ridge = "X", rise = 7, icon = "fish", extra = "crates" },
}

local HW, ZF, ZB, EAVE = 14.7, -6.35, 10.65, 12.4 -- house half width, front/back wall planes, eave height (deck-local)
local RZF, RZB = -10.4, 11.9 -- roof eaves front/back (front just covers the porch posts)
local WX, WY0, WY1 = 9, 3.0, 8.0 -- service window opening

function Builder.Build(world: Instance, Kit: any, name: string)
	local cfg = Builder.Config[name]
	local P, TRI = Kit.Part, Kit.Triangle
	local shop = (world :: any).Hub[name]
	local deck = shop:FindFirstChild("CounterAnchor", true).Parent
	local color = cfg.awning or shop.CounterBody.Color
	if not cfg.awning then
		color = iff(name == "BaitKitchen", Color3.fromRGB(244, 196, 40), Color3.fromRGB(70, 168, 40))
	end
	local _, yaw = shop.ChunkyPost.CFrame:ToOrientation()
	local F = CFrame.new(deck.Position + Vector3.new(0, deck.Size.Y / 2, 0)) * CFrame.Angles(0, yaw, 0)
	local old = shop:FindFirstChild("ReferenceStall")
	if old then old:Destroy() end
	local st = Instance.new("Folder")
	st.Name = "ReferenceStall"
	st.Parent = shop
	local rng = Random.new(#name * 97)
	local function L(x: number, y: number, z: number): CFrame return F * CFrame.new(x, y, z) end
	local function solid(p: BasePart): BasePart
		p.CanCollide, p.CanQuery, p.CanTouch = true, true, true
		return p
	end
	for _, c in shop:GetChildren() do
		if c:IsA("BasePart") and (c.Name == "RearPost" or c.Name == "PaintedBack") then
			local lp = F:PointToObjectSpace(c.Position)
			local bottom = lp.Y - c.Size.Y / 2
			local rot = c.CFrame - c.CFrame.Position
			c.Size = Vector3.new(c.Size.X, EAVE - 0.2 - bottom, c.Size.Z)
			c.CFrame = CFrame.new((F * CFrame.new(lp.X, (EAVE - 0.2 + bottom) / 2, lp.Z)).Position) * rot
		end
		if c:IsA("BasePart") and (c.Name == "ChunkyPost" or c.Name == "RearPost") then c.Color = DARK end
		if c:IsA("BasePart") and c.Name == "CounterBody" then c.Color = WOOD end
		if c:IsA("BasePart") and c.Name == "CounterLip" then c.Color = WOODL end
	end
	-- siding: horizontal planks, alternating tone with a tiny in/out offset
	local rowH = 0.9
	local function plankRow(y: number, x0: number, x1: number, z: number, along: string)
		local row = math.floor(y / rowH + 0.5)
		local tone = cfg.siding[(row % 2) + 1]
		local off = iff(row % 2 == 0, 0.06, 0)
		if along == "X" then
			solid(P(st, "Siding", Vector3.new(x1 - x0, rowH - 0.04, 0.5), L((x0 + x1) / 2, y + rowH / 2, z - off), tone))
		else
			solid(P(st, "Siding", Vector3.new(0.5, rowH - 0.04, x1 - x0), L(z + iff(z > 0, off, -off), y + rowH / 2, (x0 + x1) / 2), tone))
		end
	end
	local y = 1.2
	while y < EAVE - 0.3 do
		if y + rowH <= WY0 + 0.01 or y >= WY1 - 0.01 then
			plankRow(y, -HW, HW, ZF - 0.25, "X")
		else
			plankRow(y, -HW, -WX - 0.35, ZF - 0.25, "X")
			plankRow(y, WX + 0.35, HW, ZF - 0.25, "X")
		end
		plankRow(y, -HW, HW, ZB + 0.25, "X")
		plankRow(y, ZF, ZB, -HW - 0.25, "Z")
		plankRow(y, ZF, ZB, HW + 0.25, "Z")
		y += rowH
	end
	-- stone skirting, corner posts, wall plates
	solid(P(st, "Skirting", Vector3.new(2 * HW + 1, 1.2, 0.9), L(0, 0.6, ZF - 0.35), STONE))
	solid(P(st, "Skirting", Vector3.new(2 * HW + 1, 1.2, 0.9), L(0, 0.6, ZB + 0.35), STONE))
	for _, sx in { -1, 1 } do
		solid(P(st, "Skirting", Vector3.new(0.9, 1.2, ZB - ZF + 1), L(sx * (HW + 0.35), 0.6, (ZF + ZB) / 2), STONE))
		for _, z in { ZF, ZB } do
			solid(P(st, "CornerPost", Vector3.new(1.6, EAVE, 1.6), L(sx * (HW + 0.3), EAVE / 2, z + iff(z < 0, -0.3, 0.3)), DARK))
		end
		P(st, "WallPlate", Vector3.new(0.9, 0.7, ZB - ZF + 1.6), L(sx * (HW + 0.45), EAVE - 0.35, (ZF + ZB) / 2), DARK)
	end
	P(st, "WallPlate", Vector3.new(2 * HW + 1.6, 0.7, 0.9), L(0, EAVE - 0.35, ZF - 0.45), DARK)
	-- window frame and lattice side panels
	P(st, "WindowLintel", Vector3.new(2 * WX + 1.6, 0.8, 0.9), L(0, WY1 + 0.4, ZF - 0.45), DARK)
	local LAT = Color3.fromRGB(122, 88, 52)
	for _, sx in { -1, 1 } do
		P(st, "WindowJamb", Vector3.new(0.8, WY1 - WY0 + 0.8, 0.9), L(sx * (WX + 0.4), (WY0 + WY1) / 2, ZF - 0.45), DARK)
		local x0, x1 = sx * WX, sx * (WX - 3.6)
		for k = 0, 4 do
			P(st, "Lattice", Vector3.new(0.14, WY1 - WY0, 0.14), L(x0 + (x1 - x0) * k / 4, (WY0 + WY1) / 2, ZF - 0.2), LAT)
		end
		for k = 0, 5 do
			P(st, "Lattice", Vector3.new(3.6, 0.14, 0.14), L((x0 + x1) / 2, WY0 + (WY1 - WY0) * k / 5, ZF - 0.2), LAT)
		end
		P(st, "LatticePost", Vector3.new(0.5, WY1 - WY0, 0.6), L(x1, (WY0 + WY1) / 2, ZF - 0.3), DARK)
	end
	Kit.Awning(st, L(0, WY1 + 0.6, ZF - 1.75), 2 * WX + 2, 2.6, 1.0, color)
	-- wall lanterns
	for _, sx in { -1, 1 } do
		local x = sx * (WX + 2.6)
		P(st, "LanternBracket", Vector3.new(0.3, 0.3, 1.0), L(x, 7.6, ZF - 0.9), DARK)
		P(st, "LanternCap", Vector3.new(1.3, 0.35, 1.3), L(x, 7.45, ZF - 1.5), Color3.fromRGB(40, 36, 34))
		local g = P(st, "LanternGlow", Vector3.new(0.9, 1.3, 0.9), L(x, 6.6, ZF - 1.5), Color3.fromRGB(236, 150, 48), false)
		g.Material = Enum.Material.Neon
		for _, c in { { -0.5, -0.5 }, { 0.5, -0.5 }, { -0.5, 0.5 }, { 0.5, 0.5 } } do
			P(st, "LanternFrame", Vector3.new(0.16, 1.4, 0.16), L(x + c[1], 6.6, ZF - 1.5 + c[2]), Color3.fromRGB(40, 36, 34))
		end
		P(st, "LanternBase", Vector3.new(1.1, 0.3, 1.1), L(x, 5.8, ZF - 1.5), Color3.fromRGB(40, 36, 34))
		local light = Instance.new("PointLight")
		light.Color = Color3.fromRGB(255, 190, 110)
		light.Range = 12
		light.Brightness = 1
		light.Parent = g
	end
	-- roof: shingle strips on two slopes, ridge cap, gable ends in siding colour
	local roof = Instance.new("Folder")
	roof.Name = "Roof"
	roof.Parent = st
	local function slope(frame: CFrame, a0: number, half: number, rise: number, ridgeAt: number)
		local len = math.abs(ridgeAt - a0)
		local h = math.sqrt(len * len + rise * rise)
		local ang = math.atan2(rise, ridgeAt - a0)
		for i = 1, 4 do
			local t = (i - 0.5) / 4
			P(roof, "Shingles", Vector3.new(2 * half, 0.55, h / 4 + 0.35), frame * CFrame.new(0, EAVE + rise * t + 0.25 + (i % 2) * 0.08, a0 + (ridgeAt - a0) * t) * CFrame.Angles(-ang, 0, 0), cfg.roof[(i % 2) + 1])
		end
	end
	local rise = cfg.rise
	if cfg.ridge == "X" then
		local mid = (RZF + RZB) / 2
		slope(F, RZF, HW + 1.4, rise, mid)
		slope(F, RZB, HW + 1.4, rise, mid)
		P(roof, "RidgeCap", Vector3.new(2 * HW + 3.2, 0.7, 1.2), L(0, EAVE + rise + 0.55, mid), DARK)
		for _, sx in { -1, 1 } do
			local x = sx * (HW + 0.75)
			local m, apex = L(x, EAVE, mid).Position, L(x, EAVE + rise - 0.3, mid).Position
			TRI(roof, "Gable", m, L(x, EAVE, RZF + 0.4).Position, apex, 0.5, cfg.siding[1])
			TRI(roof, "Gable", m, L(x, EAVE, RZB - 0.4).Position, apex, 0.5, cfg.siding[1])
		end
	else
		local half, zc = (RZB - RZF) / 2, (RZF + RZB) / 2
		local Fc = F * CFrame.new(0, 0, zc) * CFrame.Angles(0, math.pi / 2, 0)
		slope(Fc, -(HW + 1.5), half, rise, 0)
		slope(Fc, HW + 1.5, half, rise, 0)
		P(roof, "RidgeCap", Vector3.new(1.2, 0.7, RZB - RZF + 0.4), L(0, EAVE + rise + 0.55, zc), DARK)
		for _, z in { RZF + 0.5, RZB - 0.5 } do
			local m, apex = L(0, EAVE, z).Position, L(0, EAVE + rise - 0.3, z).Position
			TRI(roof, "Gable", m, L(-(HW + 1.2), EAVE, z).Position, apex, 0.5, cfg.siding[1])
			TRI(roof, "Gable", m, L(HW + 1.2, EAVE, z).Position, apex, 0.5, cfg.siding[1])
		end
		P(roof, "GableBeam", Vector3.new(2 * HW + 2.6, 0.6, 0.6), L(0, EAVE + 0.1, RZF + 0.3), DARK)
	end
	-- carved wooden name board: re-skins ShopFascia, lettering instances kept
	local fas = shop.ShopFascia
	local face = fas.SignFace
	local label = fas:FindFirstChildWhichIsA("SurfaceGui", true):FindFirstChildOfClass("TextLabel")
	local w = math.clamp(#label.Text * 1.35 + 4, 9, 15)
	face.Size = Vector3.new(w, 2.5, 0.5)
	face.Color = Color3.fromRGB(116, 64, 30)
	local signCF = iff(cfg.ridge == "Z", L(-1.2, EAVE + 1.9, RZF + 0.05), L(-1.6, WY1 + 2.75, ZF - 0.85))
	face.CFrame = signCF
	for _, gui in fas:GetDescendants() do
		if gui:IsA("TextLabel") then
			gui.FontFace = Font.fromEnum(Enum.Font.LuckiestGuy)
			gui.TextColor3 = Color3.fromRGB(228, 190, 124)
			gui.TextStrokeColor3 = Color3.fromRGB(60, 30, 12)
			gui.TextStrokeTransparency = 0.55
		end
	end
	local i = 0
	for _, t in fas:GetChildren() do
		if t:IsA("BasePart") and t.Name == "SignTrim" then
			i += 1
			t.Color = DARK
			t.Size = Vector3.new(0.4, 2.9, 0.7)
			t.CFrame = signCF * CFrame.new(iff(i == 1, -1, 1) * (w / 2 + 0.2), 0, 0)
		end
	end
	P(st, "BoardEdge", Vector3.new(w + 0.8, 0.3, 0.7), signCF * CFrame.new(0, 1.4, 0), DARK)
	P(st, "BoardEdge", Vector3.new(w + 0.8, 0.3, 0.7), signCF * CFrame.new(0, -1.4, 0), DARK)
	for _, sx in { -1, 1 } do
		P(st, "BoardHanger", Vector3.new(0.25, 0.9, 0.25), signCF * CFrame.new(sx * (w / 2 - 1), 1.95, 0.1), Color3.fromRGB(60, 56, 52))
	end
	-- icon board on the viewer's left of the name board (front faces local -Z, so +X reads as left)
	local iconCF = signCF * CFrame.new(w / 2 + 2.3, 0, 0)
	P(st, "IconBoard", Vector3.new(2.8, 2.8, 0.5), iconCF, Color3.fromRGB(116, 64, 30))
	if cfg.icon == "bobber" then
		P(st, "IconRed", Vector3.new(1.5, 0.75, 0.3), iconCF * CFrame.new(0, 0.38, -0.35), Color3.fromRGB(226, 40, 30))
		P(st, "IconWhite", Vector3.new(1.5, 0.75, 0.3), iconCF * CFrame.new(0, -0.38, -0.35), Color3.fromRGB(240, 236, 226))
	elseif cfg.icon == "hook" then
		-- J-hook: eye ring, shank on the viewer's right (local -X), curved bend, upturned point with a barb
		local g = Color3.fromRGB(206, 210, 216)
		local function seg(size: Vector3, x: number, yy: number, rot: number?)
			P(st, "IconHook", size, iconCF * CFrame.new(x, yy, -0.35) * CFrame.Angles(0, 0, math.rad(rot or 0)), g)
		end
		seg(Vector3.new(0.6, 0.16, 0.3), -0.4, 1.12) -- eye top
		seg(Vector3.new(0.16, 0.5, 0.3), -0.62, 0.9) -- eye side
		seg(Vector3.new(0.16, 0.5, 0.3), -0.18, 0.9) -- eye side
		seg(Vector3.new(0.6, 0.16, 0.3), -0.4, 0.68) -- eye bottom
		seg(Vector3.new(0.3, 1.45, 0.3), -0.4, -0.05) -- shank
		seg(Vector3.new(0.3, 0.42, 0.3), -0.3, -0.83, -35) -- lower bend
		seg(Vector3.new(0.75, 0.3, 0.3), 0.08, -0.98) -- bottom of the curve
		seg(Vector3.new(0.3, 0.42, 0.3), 0.48, -0.83, 35) -- rising bend
		seg(Vector3.new(0.3, 0.75, 0.3), 0.6, -0.35) -- point
		seg(Vector3.new(0.14, 0.42, 0.3), 0.42, -0.2, 40) -- barb
	else
		P(st, "IconFish", Vector3.new(1.4, 0.8, 0.3), iconCF * CFrame.new(-0.2, 0, -0.35), Color3.fromRGB(70, 200, 230))
		P(st, "IconFish", Vector3.new(0.5, 1.0, 0.3), iconCF * CFrame.new(0.75, 0, -0.35), Color3.fromRGB(50, 170, 210))
	end
	-- per-shop props
	if cfg.extra == "buoy" then
		local b = (world :: any).Hub.Pier:FindFirstChild("DockLifebuoy")
		if b then
			local c = b:Clone()
			c.Parent = st
			local bcf = c:GetBoundingBox()
			c:PivotTo(c:GetPivot() + (L(HW - 1.5, 6.0, ZF - 0.9).Position - bcf.Position))
		end
	elseif cfg.extra == "barrels" then
		for _, xz in { { -HW + 1.2, -8.6 }, { -HW + 3.4, -8.9 } } do
			local base = L(xz[1], 0, xz[2]) * CFrame.Angles(0, rng:NextNumber(0, 1), 0)
			solid(P(st, "Barrel", Vector3.new(2, 2.6, 2), base * CFrame.new(0, 1.3, 0), WOOD))
			for _, by in { 0.5, 2.1 } do
				P(st, "BarrelBand", Vector3.new(2.15, 0.25, 2.15), base * CFrame.new(0, by, 0), Color3.fromRGB(60, 56, 52))
			end
		end
	else
		local crate = shop:FindFirstChild("CrossBracedCrate")
		if crate then
			for _, xz in { { HW - 1.5, -8.4, 0 }, { HW - 1.5, -8.4, 2.4 }, { HW - 4.2, -8.6, 0 } } do
				local c = crate:Clone()
				c.Parent = st
				local ccf, cs = c:GetBoundingBox()
				c:PivotTo(c:GetPivot() + (L(xz[1], cs.Y / 2 + xz[3], xz[2]).Position - ccf.Position))
			end
		end
	end
	for _, p in st:GetDescendants() do
		if p:IsA("BasePart") and p.MaterialVariant ~= "" then
			p.TopSurface = Enum.SurfaceType.Smooth
			p.BottomSurface = Enum.SurfaceType.Smooth
		end
	end
	return st
end

return Builder
