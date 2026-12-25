"""Add-on Blender: nút xuất mô hình sang trang xem, và tự xuất mỗi khi lưu file."""
bl_info = {
    "name": "BlenderAI: xuất sang trang xem",
    "author": "BlenderAI",
    "version": (1, 2, 0),
    "blender": (4, 2, 0),
    "location": "3D View > N > BlenderAI",
    "category": "Import-Export",
}

import os
import re
import unicodedata

import bpy
from bpy.app.handlers import persistent


def ten_file(chu):
    """Đổi tên bất kỳ thành tên file không dấu, ví dụ 'Nghê con' thành 'nghe-con'."""
    s = unicodedata.normalize("NFD", chu.replace("đ", "d").replace("Đ", "D"))
    s = "".join(c for c in s if unicodedata.category(c) != "Mn").lower()
    return re.sub(r"[^a-z0-9]+", "-", s).strip("-") or "mo-hinh"


def tuy_chon(context):
    return context.preferences.addons[__name__].preferences


def xuat(context):
    s = context.scene.blenderai
    thu_muc = bpy.path.abspath(tuy_chon(context).thu_muc)
    # File trong file-blender/xe-co/o-to/ thì xuất vào mo-hinh/xe-co/o-to/, giữ nguyên các cấp folder.
    cha = os.path.normpath(os.path.dirname(bpy.data.filepath)).split(os.sep)
    if "file-blender" in cha:
        cuoi = len(cha) - 1 - cha[::-1].index("file-blender")
        thu_muc = os.path.join(thu_muc, *cha[cuoi + 1:])
    os.makedirs(thu_muc, exist_ok=True)
    ten = s.ten or bpy.path.display_name_from_filepath(bpy.data.filepath) or "mo-hinh"
    dich = os.path.join(thu_muc, ten_file(ten) + ".glb")
    # Ghi ra file tạm rồi đổi tên, để trang xem không đọc trúng file dở dang.
    tam = os.path.join(thu_muc, "_dang-xuat.glb")
    bpy.ops.export_scene.gltf(
        filepath=tam, export_format="GLB", use_selection=s.chi_chon, use_visible=not s.chi_chon,
        export_apply=s.ap_modifier, export_animations=True, export_animation_mode="ACTIONS",
    )
    os.replace(tam, dich)
    return dich


class BLENDERAI_OT_xuat(bpy.types.Operator):
    bl_idname = "blenderai.xuat"
    bl_label = "Xuất sang trang xem"
    bl_description = "Xuất mô hình thành file .glb, trang xem sẽ tự cập nhật"

    def execute(self, context):
        if context.scene.blenderai.chi_chon and not context.selected_objects:
            self.report({"ERROR"}, "Chưa chọn vật nào. Hãy chọn vật, hoặc tắt 'Chỉ xuất vật đang chọn'.")
            return {"CANCELLED"}
        try:
            dich = xuat(context)
        except Exception as loi:
            self.report({"ERROR"}, f"Không xuất được: {loi}")
            return {"CANCELLED"}
        self.report({"INFO"}, f"Đã xuất {os.path.basename(dich)}")
        return {"FINISHED"}


class BLENDERAI_PT_bang(bpy.types.Panel):
    bl_label = "Trang xem 3D"
    bl_space_type = "VIEW_3D"
    bl_region_type = "UI"
    bl_category = "BlenderAI"

    def draw(self, context):
        s, c = context.scene.blenderai, self.layout.column()
        c.prop(s, "ten")
        c.operator("blenderai.xuat", icon="EXPORT")
        c.separator()
        c.prop(s, "tu_dong")
        c.prop(s, "chi_chon")
        c.prop(s, "ap_modifier")


class BLENDERAI_Canh(bpy.types.PropertyGroup):
    ten: bpy.props.StringProperty(name="Tên", description="Để trống thì lấy theo tên file .blend")
    tu_dong: bpy.props.BoolProperty(name="Tự xuất khi lưu (Ctrl+S)", default=True)
    chi_chon: bpy.props.BoolProperty(name="Chỉ xuất vật đang chọn", default=False)
    ap_modifier: bpy.props.BoolProperty(
        name="Áp dụng modifier khi xuất", default=True,
        description="Tắt mục này nếu mô hình dùng shape key")


class BLENDERAI_TuyChon(bpy.types.AddonPreferences):
    bl_idname = __name__
    thu_muc: bpy.props.StringProperty(name="Folder mo-hinh", subtype="DIR_PATH", default=r"D:\BlenderAI\mo-hinh")

    def draw(self, context):
        self.layout.prop(self, "thu_muc")


@persistent
def sau_khi_luu(*_):
    if bpy.context.scene.blenderai.tu_dong and not bpy.context.scene.blenderai.chi_chon:
        try:
            xuat(bpy.context)
        except Exception as loi:
            print("BlenderAI: không tự xuất được:", loi)


LOP = (BLENDERAI_Canh, BLENDERAI_TuyChon, BLENDERAI_OT_xuat, BLENDERAI_PT_bang)


def register():
    for x in LOP:
        bpy.utils.register_class(x)
    bpy.types.Scene.blenderai = bpy.props.PointerProperty(type=BLENDERAI_Canh)
    bpy.app.handlers.save_post.append(sau_khi_luu)


def unregister():
    bpy.app.handlers.save_post.remove(sau_khi_luu)
    del bpy.types.Scene.blenderai
    for x in reversed(LOP):
        bpy.utils.unregister_class(x)
