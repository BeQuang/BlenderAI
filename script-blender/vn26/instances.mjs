// One InstancedMesh per primitive. Only use for rigid scenery. Preserve original pivots for interactive objects.
export function staticBatch(THREE, scene, matrices) {
  const batch = new THREE.Group()
  scene.updateMatrixWorld(true)
  scene.traverse(node => {
    if (!node.isMesh) return
    if (node.isSkinnedMesh || node.isInstancedMesh || node.morphTargetInfluences) {
      throw new Error('Chỉ hỗ trợ mô hình tĩnh.')
    }
    const mesh = new THREE.InstancedMesh(node.geometry, node.material, matrices.length)
    mesh.name = node.name
    mesh.castShadow = node.castShadow
    mesh.receiveShadow = node.receiveShadow
    const transform = new THREE.Matrix4()
    matrices.forEach((placement, i) => mesh.setMatrixAt(i, transform.multiplyMatrices(placement, node.matrixWorld)))
    mesh.instanceMatrix.needsUpdate = true
    mesh.computeBoundingSphere()
    batch.add(mesh)
  })
  return batch
}
