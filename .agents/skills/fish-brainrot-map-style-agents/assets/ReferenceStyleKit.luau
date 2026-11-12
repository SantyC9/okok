--!strict
-- Fish a Brainrot reference-style prop kit (2026-10-10).
-- Chunky cuboid props matched to the user's reference video: cosmetic only (no collision/query/touch).

local Kit = {}

local VARIANT = "FlatPrintedStuds_20261007"

local C = {
	trunk = Color3.fromRGB(165, 86, 24),
	trunkDark = Color3.fromRGB(132, 66, 18),
	leaf = Color3.fromRGB(196, 222, 18),
	leafDark = Color3.fromRGB(140, 196, 12),
	coconut = Color3.fromRGB(110, 62, 22),
	wood = Color3.fromRGB(150, 70, 24),
	woodDark = Color3.fromRGB(104, 50, 18),
	glow = Color3.fromRGB(236, 150, 48), -- Neon brightens; this reads warm orange like the reference
	red = Color3.fromRGB(234, 40, 14),
	white = Color3.fromRGB(240, 236, 220),
	pole = Color3.fromRGB(205, 205, 212),
	stem = Color3.fromRGB(96, 168, 16),
	center = Color3.fromRGB(255, 214, 40),
	blade = Color3.fromRGB(150, 204, 14),
	bladeDark = Color3.fromRGB(104, 168, 12),
	rope = Color3.fromRGB(240, 226, 190),
}
Kit.Colors = C
Kit.FlowerColors = {
	Color3.fromRGB(60, 120, 255),
	Color3.fromRGB(255, 92, 196),
	Color3.fromRGB(166, 92, 255),
	Color3.fromRGB(255, 255, 255),
}
Kit.PennantColors = {
	Color3.fromRGB(234, 40, 14),
	Color3.fromRGB(255, 196, 30),
	Color3.fromRGB(60, 150, 255),
	Color3.fromRGB(120, 200, 20),
	Color3.fromRGB(255, 92, 196),
}

local function part(parent: Instance, name: string, size: Vector3, cf: CFrame, color: Color3, studs: boolean?): BasePart
	local p = Instance.new("Part")
	p.Name = name
	p.Size = size
	p.CFrame = cf
	p.Color = color
	p.Anchored = true
	p.CanCollide = false
	p.CanQuery = false
	p.CanTouch = false
	p.CastShadow = true
	p.TopSurface = Enum.SurfaceType.Smooth
	p.BottomSurface = Enum.SurfaceType.Smooth
	if studs ~= false then
		p.Material = Enum.Material.Plastic
		p.MaterialVariant = VARIANT
	else
		p.Material = Enum.Material.SmoothPlastic
	end
	p.Parent = parent
	return p
end

-- Right-triangle slab with right angle at m, other corners c (along base) and a (apex).
local function triangle(parent: Instance, name: string, m: Vector3, c: Vector3, a: Vector3, thick: number, color: Color3): BasePart
	local zAxis = (m - c).Unit
	local yAxis = (a - m).Unit
	local xAxis = yAxis:Cross(zAxis)
	local center = m + (c - m) / 2 + (a - m) / 2 - xAxis * thick / 2
	local w = Instance.new("WedgePart")
	w.Name = name
	w.Size = Vector3.new(thick, (a - m).Magnitude, (c - m).Magnitude)
	w.CFrame = CFrame.fromMatrix(center, xAxis, yAxis, zAxis)
	w.Color = color
	w.Anchored = true
	w.CanCollide = false
	w.CanQuery = false
	w.CanTouch = false
	w.Material = Enum.Material.Plastic
	w.MaterialVariant = VARIANT
	w.TopSurface = Enum.SurfaceType.Smooth
	w.BottomSurface = Enum.SurfaceType.Smooth
	w.Parent = parent
	return w
end

local function model(name: string, parent: Instance?): Model
	local m = Instance.new("Model")
	m.Name = name
	m.Parent = parent
	return m
end

local function finish(m: Model, root: BasePart): Model
	m.PrimaryPart = root
	return m
end

-- Segmented leaning trunk + drooping three-block fronds, like the reference palms.
function Kit.Palm(base: CFrame, rng: Random, scale: number?): Model
	local s = scale or 1
	local m = model("RefPalm")
	local segs = rng:NextInteger(7, 9)
	local segH = 1.8 * s
	local lean = math.rad(rng:NextNumber(14, 26))
	local yaw = rng:NextNumber(0, math.pi * 2)
	local dirFlat = Vector3.new(math.cos(yaw), 0, math.sin(yaw))
	local pos = base.Position
	local root: BasePart? = nil
	for i = 1, segs do
		local t = (i - 1) / (segs - 1)
		local tilt = lean * (0.25 + t) -- curves more toward the top
		local up = (Vector3.yAxis * math.cos(tilt) + dirFlat * math.sin(tilt)).Unit
		local w = (2.2 - 0.5 * t) * s
		local center = pos + up * segH / 2
		local cf = CFrame.lookAt(center, center + dirFlat:Cross(Vector3.yAxis), up)
		local seg = part(m, "Trunk", Vector3.new(w, segH * 1.02, w), cf, if i % 2 == 0 then C.trunkDark else C.trunk)
		root = root or seg
		pos += up * segH
	end
	local crown = pos
	part(m, "CrownCap", Vector3.new(2.6, 1.6, 2.6) * s, CFrame.new(crown + Vector3.yAxis * 0.4 * s) * CFrame.Angles(0, yaw, 0), C.leafDark)
	for i = 1, 3 do
		local a = yaw + i * 2.1
		part(m, "Coconut", Vector3.new(1.0, 1.0, 1.0) * s, CFrame.new(crown + Vector3.new(math.cos(a) * 1.0, -0.7, math.sin(a) * 1.0) * s) * CFrame.Angles(0, a, 0), C.coconut)
	end
	-- frond: rib blocks plus drooping side leaflets give the dense voxel crown of the reference
	local function frond(a: number, pitches: { number }, lens: { number }, widths: { number }, leaflets: number, col: Color3)
		local flat = Vector3.new(math.cos(a), 0, math.sin(a))
		local start = crown + Vector3.yAxis * 0.6 * s
		for k = 1, #pitches do
			local p = math.rad(pitches[k] + rng:NextNumber(-6, 6))
			local dir = (flat * math.cos(p) - Vector3.yAxis * math.sin(p)).Unit
			local len = lens[k] * s * rng:NextNumber(0.9, 1.15)
			local center = start + dir * len / 2
			local cf = CFrame.lookAt(center, center + dir)
			part(m, "Frond", Vector3.new(widths[k] * s, 0.55 * s, len + 0.3 * s), cf, col)
			if k <= leaflets then
				for _, side in { -1, 1 } do
					local lcf = cf * CFrame.new(side * (widths[k] / 2 + 0.45) * s, -0.2 * s, 0) * CFrame.Angles(0, 0, side * math.rad(-30))
					part(m, "Leaflet", Vector3.new(1.2 * s, 0.4 * s, len * 0.85), lcf, if col == C.leaf then C.leafDark else C.leaf)
				end
			end
			start += dir * len
		end
	end
	local lower = rng:NextInteger(9, 10)
	for f = 1, lower do
		local a = yaw + (f / lower) * math.pi * 2 + rng:NextNumber(-0.2, 0.2)
		frond(a, { -14, 12, 38 }, { 3.8, 3.5, 2.9 }, { 2.6, 2.2, 1.4 }, 2, if f % 2 == 0 then C.leaf else C.leafDark)
	end
	local upper = 5
	for f = 1, upper do
		local a = yaw + (f / upper) * math.pi * 2 + 0.6
		frond(a, { -42, -8 }, { 2.6, 2.3 }, { 2.0, 1.4 }, 0, C.leaf)
	end
	return finish(m, root :: BasePart)
end

-- Stepped earth hill with overhanging grass caps and grass drips down the sea-facing face.
-- tiers: list of {x0, x1, z0, z1, top}; bottom of the first tier is baseY. Collidable terrain.
function Kit.Hill(parent: Instance, baseY: number, tiers: { { number } }, rng: Random, earth: Color3, grass: Color3)
	local bottom = baseY
	for _, t in tiers do
		local x0, x1, z0, z1, top = t[1], t[2], t[3], t[4], t[5]
		local size = Vector3.new(x1 - x0, top - bottom, z1 - z0)
		local center = Vector3.new((x0 + x1) / 2, (top + bottom) / 2, (z0 + z1) / 2)
		local j = rng:NextNumber(0.92, 1.08)
		local h, sat, v = earth:ToHSV()
		local e = part(parent, "HillEarth", size, CFrame.new(center), Color3.fromHSV(h, sat, math.clamp(v * j, 0, 1)))
		e.CanCollide, e.CanQuery, e.CanTouch = true, true, true
		local gh, gs, gv = grass:ToHSV()
		local cap = part(parent, "HillGrass", Vector3.new(size.X + 0.8, 1.4, size.Z + 0.8), CFrame.new(center.X, top + 0.1, center.Z), Color3.fromHSV(gh, gs, math.clamp(gv * rng:NextNumber(0.94, 1.06), 0, 1)))
		cap.CanCollide, cap.CanQuery, cap.CanTouch = true, true, true
		-- grass drips hang over the front (sea-facing, -Z) edge
		local drips = math.floor(size.X / 7)
		for _ = 1, drips do
			local w = rng:NextNumber(1.5, 3.2)
			local hgt = rng:NextNumber(1.2, 2.8)
			local x = rng:NextNumber(x0 + w / 2, x1 - w / 2)
			part(parent, "GrassDrip", Vector3.new(w, hgt, 0.7), CFrame.new(x, top - 0.6 - hgt / 2 + 0.7, z0 - 0.15), cap.Color)
		end
		bottom = top
	end
end

-- Sloped striped awning (stripes run front-to-back) with a toothed valance, in a local frame where -Z is the front.
function Kit.Awning(parent: Instance, frame: CFrame, width: number, depth: number, rise: number, color: Color3)
	local stripes = math.max(3, math.floor(width / 2.6 + 0.5))
	local sw = width / stripes
	local slope = math.atan2(rise, depth)
	local len = math.sqrt(depth * depth + rise * rise)
	for i = 1, stripes do
		local x = -width / 2 + (i - 0.5) * sw
		local cf = frame * CFrame.new(x, rise / 2, 0) * CFrame.Angles(-slope, 0, 0)
		part(parent, "AwningStripe", Vector3.new(sw + 0.02, 0.5, len + 0.6), cf, if i % 2 == 1 then color else C.white)
	end
	-- valance: alternating-colour downward teeth along the low front edge
	local teeth = stripes * 2
	local tw = width / teeth
	for i = 1, teeth do
		local x = -width / 2 + (i - 0.5) * tw
		local front = frame * CFrame.new(x, -0.25, -depth / 2 - 0.3)
		local col = if i % 2 == 1 then color else C.white
		part(parent, "ValanceBand", Vector3.new(tw + 0.02, 0.8, 0.4), front * CFrame.new(0, -0.4, 0), col)
		local m = (front * CFrame.new(0, -0.8, 0)).Position
		triangle(parent, "ValanceTooth", m + frame.RightVector * 0.01, (front * CFrame.new(-tw / 2, -0.8, 0)).Position, (front * CFrame.new(0, -1.8, 0)).Position, 0.4, col)
		triangle(parent, "ValanceTooth", m - frame.RightVector * 0.01, (front * CFrame.new(tw / 2, -0.8, 0)).Position, (front * CFrame.new(0, -1.8, 0)).Position, 0.4, col)
	end
end

Kit.Part = part
Kit.Triangle = triangle

-- Square timber post with a glowing lantern box mounted on its face, as in the reference promenade.
function Kit.LampPost(base: CFrame): Model
	local m = model("RefLampPost")
	local root = part(m, "Base", Vector3.new(2.0, 1.0, 2.0), base * CFrame.new(0, 0.5, 0), C.woodDark)
	part(m, "Post", Vector3.new(1.2, 9.5, 1.2), base * CFrame.new(0, 5.25, 0), C.wood)
	part(m, "Cap", Vector3.new(1.7, 0.6, 1.7), base * CFrame.new(0, 10.2, 0), C.woodDark)
	part(m, "Arm", Vector3.new(0.8, 0.6, 1.6), base * CFrame.new(0, 9.0, -1.2), C.woodDark)
	part(m, "LanternTop", Vector3.new(1.9, 0.4, 1.9), base * CFrame.new(0, 8.5, -1.75), C.woodDark)
	local glow = part(m, "LanternGlow", Vector3.new(1.4, 1.8, 1.4), base * CFrame.new(0, 7.4, -1.75), C.glow, false)
	glow.Material = Enum.Material.Neon
	part(m, "LanternBottom", Vector3.new(1.9, 0.4, 1.9), base * CFrame.new(0, 6.3, -1.75), C.woodDark)
	for _, x in { -0.8, 0.8 } do
		part(m, "LanternFrame", Vector3.new(0.3, 1.8, 0.3), base * CFrame.new(x, 7.4, -2.5), C.woodDark)
	end
	local light = Instance.new("PointLight")
	light.Color = C.glow
	light.Range = 14
	light.Brightness = 1.2
	light.Parent = glow
	return finish(m, root)
end

-- Eight-slice red/white pyramid canopy on a thin tilted pole.
function Kit.Sunshade(base: CFrame, rng: Random): Model
	local m = model("RefSunshade")
	local tilt = CFrame.Angles(math.rad(rng:NextNumber(-8, 8)), rng:NextNumber(0, math.pi * 2), math.rad(rng:NextNumber(-8, 8)))
	local origin = base * tilt
	local rimY, R, apexH = 7.6, 5.2, 1.8
	local root = part(m, "Pole", Vector3.new(0.4, rimY + apexH, 0.4), origin * CFrame.new(0, (rimY + apexH) / 2 - 0.6, 0), C.pole, false)
	local apex = (origin * CFrame.new(0, rimY + apexH, 0)).Position
	local corners = {
		Vector3.new(R, 0, R), Vector3.new(-R, 0, R), Vector3.new(-R, 0, -R), Vector3.new(R, 0, -R),
	}
	for i = 1, 4 do
		local c1 = (origin * CFrame.new(corners[i] + Vector3.yAxis * rimY)).Position
		local c2 = (origin * CFrame.new(corners[i % 4 + 1] + Vector3.yAxis * rimY)).Position
		local mid = (c1 + c2) / 2
		triangle(m, "Canopy", mid, c1, apex, 0.35, C.red)
		triangle(m, "Canopy", mid, c2, apex, 0.35, C.white)
	end
	part(m, "TopCap", Vector3.new(0.9, 0.6, 0.9), CFrame.new(apex) * (origin - origin.Position), C.white)
	return finish(m, root)
end

function Kit.Flower(base: CFrame, color: Color3, rng: Random): Model
	local m = model("RefFlower")
	local h = rng:NextNumber(0.9, 1.6)
	local yaw = CFrame.Angles(0, rng:NextNumber(0, math.pi / 2), 0)
	local root = part(m, "Stem", Vector3.new(0.3, h, 0.3), base * CFrame.new(0, h / 2, 0), C.stem)
	local head = base * CFrame.new(0, h + 0.1, 0) * yaw
	part(m, "Center", Vector3.new(0.6, 0.4, 0.6), head, C.center)
	for _, o in { Vector3.new(0.62, 0, 0), Vector3.new(-0.62, 0, 0), Vector3.new(0, 0, 0.62), Vector3.new(0, 0, -0.62) } do
		part(m, "Petal", Vector3.new(0.7, 0.3, 0.7), head * CFrame.new(o - Vector3.yAxis * 0.03), color)
	end
	part(m, "Leaf", Vector3.new(0.7, 0.15, 0.3), base * CFrame.new(0.3, h * 0.35, 0) * CFrame.Angles(0, 0, math.rad(20)), C.stem)
	return finish(m, root)
end

function Kit.GrassTuft(base: CFrame, rng: Random): Model
	local m = model("RefGrassTuft")
	local root: BasePart? = nil
	for i = 1, rng:NextInteger(3, 5) do
		local h = rng:NextNumber(1.0, 2.2)
		local off = Vector3.new(rng:NextNumber(-0.6, 0.6), h / 2, rng:NextNumber(-0.6, 0.6))
		local cf = base * CFrame.new(off) * CFrame.Angles(math.rad(rng:NextNumber(-10, 10)), rng:NextNumber(0, 1.5), math.rad(rng:NextNumber(-10, 10)))
		local b = part(m, "Blade", Vector3.new(0.45, h, 0.45), cf, if i % 2 == 0 then C.blade else C.bladeDark)
		root = root or b
	end
	return finish(m, root :: BasePart)
end

-- Rope with alternating triangular pennants between two points.
function Kit.Bunting(a: Vector3, b: Vector3, sag: number): Model
	local m = model("RefBunting")
	local n = math.max(4, math.floor((b - a).Magnitude / 2.2))
	local root: BasePart? = nil
	local prev = a
	for i = 1, n do
		local t = i / n
		local p = a:Lerp(b, t) - Vector3.yAxis * sag * 4 * t * (1 - t)
		local mid = (prev + p) / 2
		local r = part(m, "Rope", Vector3.new(0.15, 0.15, (p - prev).Magnitude), CFrame.lookAt(mid, p), C.rope, false)
		root = root or r
		local along = (p - prev).Unit
		local c1 = prev + along * 0.25
		local c2 = p - along * 0.25
		local down = (-Vector3.yAxis + along * along.Y).Unit -- perpendicular to the rope so the wedge stays square
		local half = (c1 + c2) / 2
		local tip = half + down * 1.4
		local col = Kit.PennantColors[(i - 1) % #Kit.PennantColors + 1]
		triangle(m, "Pennant", half, c1, tip, 0.12, col)
		triangle(m, "Pennant", half, c2, tip, 0.12, col)
		prev = p
	end
	return finish(m, root :: BasePart)
end

return Kit
